# $ YkaruusMP4 - Comandos $ #

import argparse
import hashlib
from pathlib import Path

from encriptacao import MAGIC, desencriptar_bytes, encriptar_bytes
from fbe import Spinner, ansi, badge, caixa, confirmar, hexdump, perguntar, senha, tabela
from leitura import ler_arquivo
from versoes import versoes


def _parse_args(args: list[str]):
    # Lê argumentos tanto posicionais ("enc texto.txt") quanto por flags ("enc --arquivo texto.txt --senha 1234")
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("posicional", nargs="?", default=None)
    parser.add_argument("-a", "--arquivo", default=None)
    parser.add_argument("-s", "--senha", default=None)
    parser.add_argument("-n", "--nome", default=None)
    parser.add_argument("-f", "--forcar", action="store_true")  # Sobrescreve sem pedir confirmação
    ns, _ = parser.parse_known_args(args)
    return ns


def versao_total():
    maiores = ".".join(v.split(".")[0] for v in versoes.values())
    resto = ".".join(v.split(".", 1)[1] for v in versoes.values())
    hash_estetico = hashlib.sha256(resto.encode()).hexdigest()[:8]
    return f"{maiores}+{hash_estetico}"


def cmd_sair(args):
    return "sair"


def cmd_ajuda(args):
    ok = badge("OK", cor_texto=ansi.PRETO, cor_fundo=ansi.VERDE_CLARO)
    tep = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)

    def status_mod(nome: str) -> str:
        return ok if not versoes[nome].startswith("0.0.") else tep

    linhas = [
        [f"{ansi.CIANO_CLARO}ajuda{ansi.RESET}", "Mostra essa janela", ok],
        [f"{ansi.CIANO_CLARO}versao{ansi.RESET}", "Mostra as versões dos módulos", ok],
        [f"{ansi.CIANO_CLARO}ler{ansi.RESET}", "Lê os bytes de um arquivo", status_mod("leitura")],
        [f"{ansi.CIANO_CLARO}comp{ansi.RESET}", "Inicia a compactação", status_mod("compressao")],
        [
            f"{ansi.CIANO_CLARO}enc{ansi.RESET}",
            "Encripta/desencripta (--arquivo, --senha, --nome)",
            status_mod("encriptacao"),
        ],
        [f"{ansi.CIANO_CLARO}limpar{ansi.RESET}", "Limpa a tela do terminal", ok],
        [f"{ansi.CIANO_CLARO}sair{ansi.RESET}", "Finaliza o terminal interativo", ok],
    ]
    print(tabela(["Comando", "Descrição", "Status"], linhas))


def cmd_versao(args):
    titulo = f"{ansi.NEGRITO}TCTC{ansi.RESET} {ansi.CIANO_CLARO}v{versao_total()}{ansi.RESET}"
    print(titulo)

    linhas = []
    for modulo, v in versoes.items():
        status = (
            badge("ATIVO", cor_texto=ansi.PRETO, cor_fundo=ansi.VERDE_CLARO)
            if not v.startswith("0.0.")
            else badge("0.0.0", cor_texto=ansi.BRANCO, cor_fundo=ansi.CINZA)
        )
        linhas.append([modulo, f"{ansi.CIANO}{v}{ansi.RESET}", status])

    print(tabela(["Módulo", "Versão", "Estado"], linhas))


def cmd_ler(args):
    ns = _parse_args(args)
    caminho = ns.arquivo or ns.posicional or perguntar("Caminho do arquivo")
    if not caminho:
        return

    res = ler_arquivo(caminho)
    if "erro" in res:
        err = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
        print(f"{err} {res['erro']}")
        return

    info_linhas = [
        ["Nome", f"{ansi.NEGRITO}{res['nome']}{ansi.RESET}"],
        ["Tipo MIME", res["tipo_mime"]],
        ["Tamanho", f"{res['tamanho']} bytes ({res['tamanho_kb']} KB)"],
        ["Legível (UTF-8)", "Sim" if res["texto_legivel"] else "Não (Binário)"],
        ["SHA-256", f"{ansi.CINZA}{res['sha256']}{ansi.RESET}"],
    ]
    print(tabela(["Propriedade", "Valor"], info_linhas))

    print(f"\n{ansi.CIANO_CLARO}Prévia dos bytes (Hexdump):{ansi.RESET}")
    print(caixa(hexdump(res["dados"], limite=64), titulo=res["nome"], cor_borda=ansi.CINZA))


def cmd_comp(args):
    tag = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
    print(f"{tag} Trabalho em Progresso! (Módulo de compressão)")


def cmd_enc(args):
    ns = _parse_args(args)
    caminho_str = ns.arquivo or ns.posicional or perguntar("Caminho do arquivo")
    if not caminho_str:
        return

    res = ler_arquivo(caminho_str)
    if "erro" in res:
        err = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
        print(f"{err} {res['erro']}")
        return

    arquivo_origem = Path(res["caminho"])
    dados = res["dados"]
    eh_tctc = arquivo_origem.suffix.lower() == ".tctc" or dados.startswith(MAGIC)

    if eh_tctc:
        # --- MODO DESENCRIPTAR ---
        chave = ns.senha if ns.senha else senha("Senha para desencriptar")
        if not chave:
            return

        sp = Spinner("Desencriptando e verificando integridade...")
        sp.iniciar()
        resultado = desencriptar_bytes(dados, chave)
        sp.parar()

        if "erro" in resultado:
            err = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
            print(f"{err} {resultado['erro']}")
            return

        destino = (
            arquivo_origem.with_suffix("")
            if arquivo_origem.suffix.lower() == ".tctc"
            else arquivo_origem.with_name(arquivo_origem.name + ".dec")
        )

        if destino.exists() and not ns.forcar:
            if not confirmar(f"O arquivo '{destino.name}' já existe. Deseja sobrescrever?", padrao=False):
                aviso = badge("AVISO", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
                print(f"{aviso} Operação cancelada para manter o arquivo existente.")
                return

        destino.write_bytes(resultado["dados"])

        ok = badge("DESENCRIPTADO", cor_texto=ansi.PRETO, cor_fundo=ansi.VERDE_CLARO)
        print(f"{ok} Arquivo restaurado com sucesso!")
        print(
            tabela(
                ["Origem (.tctc)", "Arquivo Restaurado", "Tamanho"],
                [
                    [
                        arquivo_origem.name,
                        f"{ansi.VERDE_CLARO}{destino.name}{ansi.RESET}",
                        f"{len(resultado['dados'])} bytes",
                    ]
                ],
            )
        )

    else:
        # --- MODO ENCRIPTAR ---
        if ns.senha:
            chave = ns.senha
        else:
            chave = senha("Crie uma senha para proteger o arquivo")
            if not chave:
                return
            confirmacao = senha("Confirme a senha")
            if chave != confirmacao:
                err = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
                print(f"{err} As senhas não coincidem!")
                return

        # Se passou --nome, usa ele; se passou --senha direto via flag sem --nome, mantém o original; senão pergunta
        if ns.nome:
            novo_nome = ns.nome
        elif ns.senha:
            novo_nome = arquivo_origem.stem
        else:
            novo_nome = perguntar(
                "Renomear arquivo? (em branco mantém o original)",
                padrao=arquivo_origem.stem,
            )

        extensao_original = arquivo_origem.suffix
        if extensao_original and novo_nome.lower().endswith(extensao_original.lower()):
            nome_base = novo_nome
        else:
            nome_base = f"{novo_nome}{extensao_original}"

        destino = arquivo_origem.with_name(f"{nome_base}.tctc")

        if destino.exists() and not ns.forcar:
            if not confirmar(f"O arquivo '{destino.name}' já existe. Deseja sobrescrever?", padrao=False):
                aviso = badge("AVISO", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
                print(f"{aviso} Operação cancelada para manter o arquivo existente.")
                return

        sp = Spinner("Derivando chave e encriptando bytes...")
        sp.iniciar()
        pacote_tctc = encriptar_bytes(dados, chave)
        sp.parar()

        destino.write_bytes(pacote_tctc)

        ok = badge("ENCRIPTADO", cor_texto=ansi.PRETO, cor_fundo=ansi.CIANO_CLARO)
        print(f"{ok} Arquivo protegido criado (original mantido)!")
        print(
            tabela(
                ["Original (Mantido)", "Novo Arquivo (.tctc)", "Tamanho Final"],
                [[arquivo_origem.name, f"{ansi.CIANO_CLARO}{destino.name}{ansi.RESET}", f"{len(pacote_tctc)} bytes"]],
            )
        )


COMANDOS = {
    "sair": cmd_sair,
    "ajuda": cmd_ajuda,
    "versao": cmd_versao,
    "ler": cmd_ler,
    "comp": cmd_comp,
    "enc": cmd_enc,
}
