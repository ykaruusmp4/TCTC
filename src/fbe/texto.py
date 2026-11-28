# O Python normal conta os códigos invisíveis de cor como se fossem letras reais.
# Ex: "\033[31mOi\033[0m" tem 2 letras visíveis, mas len() diz que tem 11!
# Esse arquivo resolve isso para não entortar nossas caixas e tabelas.

import re
import shutil

# Padrão que encontra qualquer código ANSI escondido no meio de um texto
_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")


def strip_ansi(texto: str) -> str:
    # Arranca fora todos os códigos de cor e deixa só o texto puro
    return _ANSI_RE.sub("", texto)


def largura_visual(texto: str) -> int:
    # Conta quantas letras realmente aparecem na tela (ignorando as cores)
    return len(strip_ansi(texto))


def largura_terminal(padrao: int = 80) -> int:
    # Descobre quantas colunas de largura a janela do seu terminal tem agora
    return shutil.get_terminal_size((padrao, 24)).columns


def truncar(texto: str, max_largura: int) -> str:
    # Se o texto for maior que 'max_largura', corta ele e bota "..." no final
    if largura_visual(texto) <= max_largura:
        return texto
    limpo = strip_ansi(texto)
    return limpo[: max(0, max_largura - 3)] + "..."


def pad(texto: str, largura: int, alinhamento: str = "esq", preenchimento: str = " ") -> str:
    # Completa o texto com espaços até atingir o tamanho exato de 'largura',
    # garantindo que as bordas das tabelas e caixas fiquem sempre retinhas.
    dif = max(0, largura - largura_visual(texto))
    if alinhamento == "dir":
        return (preenchimento * dif) + texto
    if alinhamento == "centro":
        esq = dif // 2
        dir_ = dif - esq
        return (preenchimento * esq) + texto + (preenchimento * dir_)
    return texto + (preenchimento * dif)
