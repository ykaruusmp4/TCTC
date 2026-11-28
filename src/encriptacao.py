# $ YkaruusMP4 - Encriptacao $  #

# Módulo de encriptação 100% Python puro (zero dependências externas / sem pip).
# Usa apenas bibliotecas nativas: hashlib (SHA-256 + PBKDF2), hmac, os e struct.

import hashlib
import hmac
import os

# Assinatura fixa no começo do arquivo para o TCTC reconhecer que o arquivo é dele
MAGIC = b"TCTC"
TAMANHO_SALT = 16
TAMANHO_NONCE = 16
TAMANHO_MAC = 32
ITERACOES = 200_000  # Deixa ataques de força bruta na senha bem lentos


def _derivar_chaves(senha: str, salt: bytes) -> tuple[bytes, bytes]:
    # Transforma uma senha comum (ex: "1234") em 64 bytes aleatórios e seguros.
    # Depois divide ao meio: 32 bytes para embaralhar os dados e 32 bytes para assinar (HMAC).
    material = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES, dklen=64)
    return material[:32], material[32:]


def _gerar_fluxo(chave: bytes, nonce: bytes, tamanho: int) -> bytes:
    # Cria uma sequência infinita de bytes imprevisíveis usando SHA-256 em modo contador (CTR).
    # Para cada bloco de 32 bytes, mistura: chave + nonce + número do bloco.
    blocos = []
    contador = 0
    gerado = 0

    while gerado < tamanho:
        contador_bytes = contador.to_bytes(8, "big")
        bloco = hashlib.sha256(chave + nonce + contador_bytes).digest()
        blocos.append(bloco)
        gerado += len(bloco)
        contador += 1

    return b"".join(blocos)[:tamanho]


def _xor_bytes(dados: bytes, fluxo: bytes) -> bytes:
    # Aplica operação XOR entre os dados originais e o fluxo gerado.
    # A mágica do XOR: rodar uma vez embaralha; rodar de novo com o mesmo fluxo desembaralha!
    return bytes(a ^ b for a, b in zip(dados, fluxo))


def encriptar_bytes(dados: bytes, senha: str) -> bytes:
    # Gera salt e nonce totalmente aleatórios pelo sistema operacional a cada nova encriptação
    salt = os.urandom(TAMANHO_SALT)
    nonce = os.urandom(TAMANHO_NONCE)

    chave_cifra, chave_mac = _derivar_chaves(senha, salt)

    # Embaralha os dados usando o fluxo gerado
    fluxo = _gerar_fluxo(chave_cifra, nonce, len(dados))
    cifrado = _xor_bytes(dados, fluxo)

    # Cria um selo de segurança (HMAC) para garantir que ninguém alterou o arquivo
    # e para sabermos na hora se a senha digitada no futuro está certa ou errada
    cabecalho_base = MAGIC + salt + nonce
    mac = hmac.new(chave_mac, cabecalho_base + cifrado, hashlib.sha256).digest()

    # Junta tudo no formato final: [TCTC (4B)] + [SALT (16B)] + [NONCE (16B)] + [MAC (32B)] + [DADOS]
    return cabecalho_base + mac + cifrado


def desencriptar_bytes(pacote: bytes, senha: str) -> dict:
    tamanho_cabecalho = len(MAGIC) + TAMANHO_SALT + TAMANHO_NONCE + TAMANHO_MAC

    # Verifica se o arquivo tem pelo menos o tamanho mínimo do cabeçalho
    if len(pacote) < tamanho_cabecalho:
        return {"erro": "Arquivo inválido ou corrompido (menor que o cabeçalho TCTC)."}

    # Confere se os primeiros 4 bytes são mesmo 'TCTC'
    if pacote[:4] != MAGIC:
        return {"erro": "Este arquivo não está no formato TCTC."}

    # Fatia o cabeçalho para recuperar cada pedaço guardado na hora da encriptação
    salt = pacote[4:20]
    nonce = pacote[20:36]
    mac_guardado = pacote[36:68]
    cifrado = pacote[68:]

    chave_cifra, chave_mac = _derivar_chaves(senha, salt)

    # Recalcula o selo HMAC e compara com o que estava salvo no arquivo
    mac_calculado = hmac.new(chave_mac, pacote[:36] + cifrado, hashlib.sha256).digest()
    if not hmac.compare_digest(mac_guardado, mac_calculado):
        return {"erro": "Senha incorreta ou arquivo adulterado!"}

    # Como o selo bateu, gera o mesmo fluxo e aplica XOR para recuperar os bytes originais
    fluxo = _gerar_fluxo(chave_cifra, nonce, len(cifrado))
    originais = _xor_bytes(cifrado, fluxo)

    return {"dados": originais}
