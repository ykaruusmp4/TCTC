# $ YkaruusMP4 - Comandos $ #
import hashlib

from fbe import ansi, badge, tabela
from versoes import versoes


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

    linhas = [
        [f"{ansi.CIANO_CLARO}ajuda{ansi.RESET}", "Mostra essa janela", ok],
        [f"{ansi.CIANO_CLARO}versao{ansi.RESET}", "Mostra as versões dos módulos", ok],
        [f"{ansi.CIANO_CLARO}ler{ansi.RESET}", "Lê os bytes de um arquivo", tep],
        [f"{ansi.CIANO_CLARO}comp{ansi.RESET}", "Inicia a compactação", tep],
        [f"{ansi.CIANO_CLARO}enc{ansi.RESET}", "Inicia a encriptação", tep],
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
    tag = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
    print(f"{tag} Trabalho em Progresso! (Módulo de leitura)")


def cmd_comp(args):
    tag = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
    print(f"{tag} Trabalho em Progresso! (Módulo de compressão)")


def cmd_enc(args):
    tag = badge("TEP", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
    print(f"{tag} Trabalho em Progresso! (Módulo de encriptação)")


COMANDOS = {
    "sair": cmd_sair,
    "ajuda": cmd_ajuda,
    "versao": cmd_versao,
    "ler": cmd_ler,
    "comp": cmd_comp,
    "enc": cmd_enc,
}
