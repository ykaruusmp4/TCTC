# $ YkaruusMP4 - Interface $ #

# shlex é uma ferramenta do próprio Python que quebra o que o usuário digita em pedaços,
# mas respeitando aspas (ex: 'ler "meu arquivo.txt"' vira ['ler', 'meu arquivo.txt'] sem quebrar no espaço)
import shlex

# Importa o dicionário COMANDOS lá do comandos.py (onde fica a lista do que cada palavra faz)
from comandos import COMANDOS

# Importa as ferramentas visuais do nosso framework de estilos (cores, etiquetas e caixas)
from fbe import ansi, badge, caixa


def repl():
    # REPL = Read-Eval-Print Loop (Ler, Executar, Mostrar e Repetir).
    # É o coração do terminal interativo que fica esperando você digitar comandos.

    # Monta as duas linhas de texto que aparecem dentro da caixa de boas-vindas no topo
    banner = [
        f"{ansi.NEGRITO}TCTC{ansi.RESET} — ferramenta de compressão e encriptação.",
        f"{ansi.CINZA}Linha de comando interativa. Digite '{ansi.CIANO}ajuda{ansi.CINZA}' para começar.{ansi.RESET}",
    ]
    # Desenha a caixa arredondada na tela com o título 'TCTC'
    print(caixa(banner, titulo="TCTC", cor_borda=ansi.CIANO))

    # Define o visual da setinha onde você digita (ex: "tctc ❯ ")
    prompt = f"\n{ansi.CIANO_CLARO}{ansi.NEGRITO}tctc{ansi.RESET} {ansi.CINZA}❯{ansi.RESET} "

    # Loop infinito: mantém o programa aberto rodando até o usuário mandar sair
    while True:
        try:
            # Fica parado esperando o usuário digitar algo e apertar Enter.
            # O .strip() apaga espaços inúteis antes e depois do que foi digitado.
            entrada = input(prompt).strip()

            # Se o usuário só apertou Enter sem escrever nada, volta pro começo do loop
            if not entrada:
                continue

            # Separa a primeira palavra (nome do comando) do resto (os argumentos/caminhos).
            # Ex: se digitar "ler foto.png", nome = "ler" e args = ["foto.png"]
            nome, *args = shlex.split(entrada)

            # Procura no dicionário COMANDOS se existe alguma função ligada a esse nome
            comando = COMANDOS.get(nome)

            # Se não achou nada (comando digitado errado ou inexistente), mostra um aviso amarelo
            if comando is None:
                aviso = badge("AVISO", cor_texto=ansi.PRETO, cor_fundo=ansi.AMARELO_CLARO)
                print(
                    f"{aviso} Comando desconhecido: '{ansi.NEGRITO}{nome}{ansi.RESET}'. "
                    f"Digite '{ansi.CIANO}ajuda{ansi.RESET}'."
                )
                continue

            # Roda a função do comando passando os argumentos.
            # Se a função devolver a palavra "sair" (caso do cmd_sair), quebra o loop e fecha o programa.
            if comando(args) == "sair":
                print(f"{ansi.CINZA}Encerrando TCTC...{ansi.RESET}")
                break

        # Se o usuário apertar Ctrl+C no teclado, não deixa o programa crashar feio; só fecha educadamente
        except KeyboardInterrupt:
            print(f"\n\n{ansi.AMARELO}[!]{ansi.RESET} REPL encerrado pelo usuário.")
            break

        # Se der qualquer outro erro inesperado dentro de algum comando, captura aqui,
        # mostra uma etiqueta vermelha de ERRO e mantém o terminal aberto sem fechar na cara do usuário
        except Exception as erro:
            err_badge = badge("ERRO", cor_texto=ansi.BRANCO_CLARO, cor_fundo=ansi.VERMELHO)
            print(f"{err_badge} {ansi.VERMELHO}[{type(erro).__name__}]{ansi.RESET} -> {erro}")
