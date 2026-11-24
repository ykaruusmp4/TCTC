ESC = "\033["
RESET = f"{ESC}0m"

NEGRITO = f"{ESC}1m"
FRACO = f"{ESC}2m"
ITALICO = f"{ESC}3m"
SUBLINHADO = f"{ESC}4m"
INVERTIDO = f"{ESC}7m"

PRETO = f"{ESC}30m"
VERMELHO = f"{ESC}31m"
VERDE = f"{ESC}32m"
AMARELO = f"{ESC}33m"
AZUL = f"{ESC}34m"
MAGENTA = f"{ESC}35m"
CIANO = f"{ESC}36m"
BRANCO = f"{ESC}37m"

CINZA = f"{ESC}90m"
VERMELHO_CLARO = f"{ESC}91m"
VERDE_CLARO = f"{ESC}92m"
AMARELO_CLARO = f"{ESC}93m"
AZUL_CLARO = f"{ESC}94m"
MAGENTA_CLARO = f"{ESC}95m"
CIANO_CLARO = f"{ESC}96m"
BRANCO_CLARO = f"{ESC}97m"

LIMPAR_TELA = f"{ESC}2J{ESC}H"
LIMPAR_LINHA = f"{ESC}2K\r"
ESCONDER_CURSOR = f"{ESC}?25l"
MOSTRAR_CURSOR = f"{ESC}?25h"


def rgb(r: int, g: int, b: int) -> str:
    return f"{ESC}38;2;{r};{g};{b}m"


def bg_rgb(r: int, g: int, b: int) -> str:
    return f"{ESC}48;2;{r};{g};{b}m"


def estilizar(texto: str, *estilos: str) -> str:
    prefixo = "".join(estilos)
    return f"{prefixo}{texto}{RESET}"
