# Códigos ANSI são comandos invisíveis que o terminal entende para pintar letras,
# mudar o fundo, deixar em negrito ou mover/apagar coisas na tela.

ESC = "\033["  # Caractere especial que avisa o terminal: "vem um comando visual aí"
RESET = f"{ESC}0m"  # Desliga todas as cores e volta o texto ao normal (se esquecer, pinta tudo depois)

# Estilos de fonte
NEGRITO = f"{ESC}1m"
FRACO = f"{ESC}2m"
ITALICO = f"{ESC}3m"
SUBLINHADO = f"{ESC}4m"
INVERTIDO = f"{ESC}7m"  # Troca a cor da letra com a cor do fundo

# Cores básicas de texto
PRETO = f"{ESC}30m"
VERMELHO = f"{ESC}31m"
VERDE = f"{ESC}32m"
AMARELO = f"{ESC}33m"
AZUL = f"{ESC}34m"
MAGENTA = f"{ESC}35m"
CIANO = f"{ESC}36m"
BRANCO = f"{ESC}37m"

# Cores claras / brilhantes
CINZA = f"{ESC}90m"
VERMELHO_CLARO = f"{ESC}91m"
VERDE_CLARO = f"{ESC}92m"
AMARELO_CLARO = f"{ESC}93m"
AZUL_CLARO = f"{ESC}94m"
MAGENTA_CLARO = f"{ESC}95m"
CIANO_CLARO = f"{ESC}96m"
BRANCO_CLARO = f"{ESC}97m"

# Comandos para controlar a tela e o cursor
LIMPAR_TELA = f"{ESC}2J{ESC}H"  # Apaga tudo na tela e joga o cursor pro topo esquerdo
LIMPAR_LINHA = f"{ESC}2K\r"  # Apaga só a linha atual e volta o cursor pro começo dela
ESCONDER_CURSOR = f"{ESC}?25l"  # Esconde aquele tracinho piscando (bom para animações)
MOSTRAR_CURSOR = f"{ESC}?25h"  # Faz o tracinho piscando voltar a aparecer


def rgb(r: int, g: int, b: int) -> str:
    # Cria qualquer cor de texto misturando Vermelho, Verde e Azul (de 0 a 255)
    return f"{ESC}38;2;{r};{g};{b}m"


def bg_rgb(r: int, g: int, b: int) -> str:
    # Igual ao rgb(), mas pinta a cor de FUNDO atrás da letra
    return f"{ESC}48;2;{r};{g};{b}m"


def estilizar(texto: str, *estilos: str) -> str:
    # Atalho prático: junta quantos estilos você passar (ex: VERDE, NEGRITO),
    # coloca o texto no meio e já fecha com RESET no final automaticamente.
    prefixo = "".join(estilos)
    return f"{prefixo}{texto}{RESET}"
