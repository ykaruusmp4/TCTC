import sys

from comandos import COMANDOS
from fbe import ansi, badge
from ui import repl


def main():
    # sys.argv[1:] pega tudo que foi digitado depois de "python src/main.py".
    # Ex: ["enc", "--arquivo", "textosecreto.txt", "--senha", "1234"]
    args_cli = sys.argv[1:]

    # Se não passou nenhum argumento na linha de comando, abre o modo interativo (REPL)
    if not args_cli:
        repl()
        return

    # Modo CLI direto: pega o primeiro argumento como nome do comando e o resto como parâmetros
    nome, *args = args_cli
    comando = COMANDOS.get(nome)

    if comando is None:
        aviso = badge("AVISO", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
        print(
            f"{aviso} Comando desconhecido: '{ansi.NEGRITO}{nome}{ansi.RESET}'. Digite '{ansi.CIANO}ajuda{ansi.RESET}'."
        )
        sys.exit(1)

    # Executa o comando direto no terminal e encerra sem abrir o REPL
    comando(args)


if __name__ == "__main__":
    main()
