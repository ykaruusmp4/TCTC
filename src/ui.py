# $ YkaruusMP4 - Interface $ #
import shlex

from comandos import COMANDOS
from fbe import ansi, badge, caixa


def repl():
    banner = [
        f"{ansi.NEGRITO}TCTC{ansi.RESET} — ferramenta de compressão e encriptação.",
        f"{ansi.CINZA}Linha de comando interativa. Digite '{ansi.CIANO}ajuda{ansi.CINZA}' para começar.{ansi.RESET}",
    ]
    print(caixa(banner, titulo="TCTC", cor_borda=ansi.CIANO))

    prompt = f"\n{ansi.CIANO_CLARO}{ansi.NEGRITO}tctc{ansi.RESET} {ansi.CINZA}❯{ansi.RESET} "

    while True:
        try:
            entrada = input(prompt).strip()
            if not entrada:
                continue

            nome, *args = shlex.split(entrada)
            comando = COMANDOS.get(nome)

            if comando is None:
                aviso = badge("AVISO", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
                print(
                    f"{aviso} Comando desconhecido: '{ansi.NEGRITO}{nome}{ansi.RESET}'. "
                    f"Digite '{ansi.CIANO}ajuda{ansi.RESET}'."
                )
                continue

            if comando(args) == "sair":
                print(f"{ansi.CINZA}Encerrando TCTC...{ansi.RESET}")
                break

        except KeyboardInterrupt:
            print(f"\n\n{ansi.AMARELO}[!]{ansi.RESET} REPL encerrado pelo usuário.")
            break

        except Exception as erro:
            err_badge = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
            print(f"{err_badge} {ansi.VERMELHO}[{type(erro).__name__}]{ansi.RESET} -> {erro}")
