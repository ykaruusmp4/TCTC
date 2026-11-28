# $ YkaruusMP4 - Interface $ #

import re
import shlex
import sys

# readline é nativo no Linux/Termux e ativa automaticamente as setinhas (← → ↑ ↓)
# e a navegação pelo histórico de comandos dentro do input()
try:
    import readline
except ImportError:
    readline = None

from comandos import COMANDOS
from fbe import ansi, badge, caixa


def _configurar_terminal():
    # Desativa a flag ECHOCTL no Linux/Termux:
    # impede que apertar teclas como Ctrl+O sujem o terminal desenhando "^O" na tela.
    if not sys.stdin.isatty():
        return
    try:
        import termios

        fd = sys.stdin.fileno()
        attrs = termios.tcgetattr(fd)
        attrs[3] &= ~termios.ECHOCTL
        termios.tcsetattr(fd, termios.TCSADRAIN, attrs)
    except Exception:
        pass


def _sanitizar_historico(linha: str) -> str:
    # Se o comando digitado tiver "--senha valor" ou "-s valor", corta o valor da senha
    # deixando só "--senha " para ela nunca aparecer quando você voltar no histórico com ↑!
    return re.sub(r"(--senha|-s)(\s+)(?:\"[^\"]*\"|'[^']*'|\S+)", r"\1\2", linha)


def repl():
    _configurar_terminal()

    # Desliga o histórico automático do readline para nós mesmos salvarmos a versão limpa (sem senha)
    if readline is not None:
        readline.set_auto_history(False)

    banner = [
        f"{ansi.NEGRITO}TCTC{ansi.RESET} — ferramenta de compressão e encriptação.",
        f"{ansi.CINZA}Digite '{ansi.CIANO}ajuda{ansi.CINZA}' para começar ou '{ansi.CIANO}limpar{ansi.CINZA}' para limpar a tela.{ansi.RESET}",
    ]
    print(caixa(banner, titulo="TCTC", cor_borda=ansi.CIANO))

    prompt = f"\n{ansi.CIANO_CLARO}{ansi.NEGRITO}tctc{ansi.RESET} {ansi.CINZA}❯{ansi.RESET} "

    while True:
        try:
            entrada = input(prompt).strip()
            if not entrada:
                continue

            # Guarda o comando no histórico das setinhas, mas censurando qualquer --senha digitada
            if readline is not None:
                linha_limpa = _sanitizar_historico(entrada)
                total = readline.get_current_history_length()
                ultimo = readline.get_history_item(total) if total > 0 else None
                if linha_limpa != ultimo:
                    readline.add_history(linha_limpa)

            nome, *args = shlex.split(entrada)

            # Comando embutido para limpar o output do terminal
            if nome in ("limpar", "clear"):
                sys.stdout.write(ansi.LIMPAR_TELA)
                sys.stdout.flush()
                continue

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
