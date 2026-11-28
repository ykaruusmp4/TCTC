# $ YkaruusMP4 - Comandos $ #

# hashlib serve para gerar hashes (tipo aquelas assinaturas únicas SHA-256)
import hashlib

# Puxa os componentes visuais do nosso FBE (cores, etiquetas, caixas, hexdump, perguntas e tabelas)
from fbe import ansi, badge, caixa, hexdump, perguntar, tabela

# Puxa a função ler_arquivo que você (oEdicode) criou lá no leitura.py!
from leitura import ler_arquivo

# Puxa o dicionário com as versões de cada módulo lá do versoes.py
from versoes import versoes


def versao_total():
    # Junta o primeiro número de cada módulo (ex: "1", "0", "0", "1" viram "1.0.0.1")
    maiores = ".".join(v.split(".")[0] for v in versoes.values())
    # Pega o resto dos números de versão só pra gerar um código visual curto (hash) no final
    resto = ".".join(v.split(".", 1)[1] for v in versoes.values())
    hash_estetico = hashlib.sha256(resto.encode()).hexdigest()[:8]
    return f"{maiores}+{hash_estetico}"


def cmd_sair(args):
    # Só devolve a palavra "sair" pro loop lá do ui.py saber que é hora de encerrar o programa
    return "sair"


def cmd_ajuda(args):
    # Cria as duas etiquetinhas coloridas (OK verde e TEP amarelo = Trabalho Em Progresso)
    ok = badge("OK", cor_texto=ansi.PRETO, cor_fundo=ansi.VERDE_CLARO)
    tep = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)

    # Funçãozinha rápida que olha no versoes.py: se o módulo não for "0.0.0", já marca como OK
    def status_mod(nome: str) -> str:
        return ok if not versoes[nome].startswith("0.0.") else tep

    # Monta cada linha da tabela de ajuda: [Nome do comando, O que faz, Etiqueta de status]
    linhas = [
        [f"{ansi.CIANO_CLARO}ajuda{ansi.RESET}", "Mostra essa janela", ok],
        [f"{ansi.CIANO_CLARO}versao{ansi.RESET}", "Mostra as versões dos módulos", ok],
        [f"{ansi.CIANO_CLARO}ler{ansi.RESET}", "Lê os bytes de um arquivo", status_mod("leitura")],
        [f"{ansi.CIANO_CLARO}comp{ansi.RESET}", "Inicia a compactação", status_mod("compressao")],
        [f"{ansi.CIANO_CLARO}enc{ansi.RESET}", "Inicia a encriptação", status_mod("encriptacao")],
        [f"{ansi.CIANO_CLARO}sair{ansi.RESET}", "Finaliza o terminal interativo", ok],
    ]
    # Imprime tudo alinhado usando o gerador de tabela do FBE
    print(tabela(["Comando", "Descrição", "Status"], linhas))


def cmd_versao(args):
    # Mostra o título com a versão geral calculada lá em cima
    titulo = f"{ansi.NEGRITO}TCTC{ansi.RESET} {ansi.CIANO_CLARO}v{versao_total()}{ansi.RESET}"
    print(titulo)

    # Passa por cada módulo do versoes.py e decide se coloca a etiqueta verde ATIVO ou cinza 0.0.0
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
    # Se o usuário já digitou o caminho junto (ex: "ler teste.txt"), pega o primeiro argumento (args[0]).
    # Se ele só digitou "ler", abre uma pergunta na tela pedindo o caminho.
    caminho = args[0] if args else perguntar("Caminho do arquivo")
    if not caminho:
        return

    # Chama a sua função do leitura.py e guarda o dicionário que ela devolve
    res = ler_arquivo(caminho)

    # Se o leitura.py devolveu a chave "erro" (ex: arquivo não existe), mostra o aviso e para aqui
    if "erro" in res:
        err = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
        print(f"{err} {res['erro']}")
        return

    # Monta a tabela com as informações que o leitura.py descobriu sobre o arquivo
    info_linhas = [
        ["Nome", f"{ansi.NEGRITO}{res['nome']}{ansi.RESET}"],
        ["Tipo MIME", res["tipo_mime"]],
        ["Tamanho", f"{res['tamanho']} bytes ({res['tamanho_kb']} KB)"],
        ["Legível (UTF-8)", "Sim" if res["texto_legivel"] else "Não (Binário)"],
        ["SHA-256", f"{ansi.CINZA}{res['sha256']}{ansi.RESET}"],
    ]
    print(tabela(["Propriedade", "Valor"], info_linhas))

    # Pega os primeiros 64 bytes puros do arquivo e joga no hexdump do FBE dentro de uma caixa
    print(f"\n{ansi.CIANO_CLARO}Prévia dos bytes (Hexdump):{ansi.RESET}")
    print(caixa(hexdump(res["dados"], limite=64), titulo=res["nome"], cor_borda=ansi.CINZA))


def cmd_comp(args):
    # Placeholder enquanto o módulo de compressão ainda está sendo feito
    tag = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
    print(f"{tag} Trabalho em Progresso! (Módulo de compressão)")


def cmd_enc(args):
    # Placeholder enquanto o módulo de encriptação ainda está sendo feito
    tag = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
    print(f"{tag} Trabalho em Progresso! (Módulo de encriptação)")


# Esse dicionário é o "mapa" que o ui.py usa para ligar o que foi digitado à função certa.
# IMPORTANTE: repare que aqui passamos o nome da função SEM parênteses (ex: cmd_ler, e não cmd_ler()),
# porque queremos guardar a função para rodar depois, e não executar ela agora.
COMANDOS = {
    "sair": cmd_sair,
    "ajuda": cmd_ajuda,
    "versao": cmd_versao,
    "ler": cmd_ler,
    "comp": cmd_comp,
    "enc": cmd_enc,
}
