"""Utilitários para medir, cortar e alinhar textos que contêm códigos de cor ANSI."""

import re
import shutil

# Regex que detecta qualquer sequência de escape ANSI (cores, negrito, etc.)
_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")


def strip_ansi(texto: str) -> str:
    """Remove todos os códigos ANSI de uma string, deixando só o texto puro."""
    return _ANSI_RE.sub("", texto)


def largura_visual(texto: str) -> int:
    """Calcula quantos caracteres o texto realmente ocupa na tela (ignorando cores)."""
    return len(strip_ansi(texto))


def largura_terminal(padrao: int = 80) -> int:
    """Retorna a quantidade de colunas atual do terminal (usa 'padrao' se falhar)."""
    return shutil.get_terminal_size((padrao, 24)).columns


def truncar(texto: str, max_largura: int) -> str:
    """Corta o texto se passar de 'max_largura' e coloca '...' no final."""
    if largura_visual(texto) <= max_largura:
        return texto
    limpo = strip_ansi(texto)
    return limpo[: max(0, max_largura - 3)] + "..."


def pad(texto: str, largura: int, alinhamento: str = "esq", preenchimento: str = " ") -> str:
    """
    Preenche o texto com espaços (ou outro caractere) até atingir 'largura',
    sem quebrar o alinhamento quando o texto tem cores ANSI.

    alinhamento: 'esq' (esquerda), 'dir' (direita) ou 'centro'.
    """
    dif = max(0, largura - largura_visual(texto))
    if alinhamento == "dir":
        return (preenchimento * dif) + texto
    if alinhamento == "centro":
        esq = dif // 2
        dir_ = dif - esq
        return (preenchimento * esq) + texto + (preenchimento * dir_)
    return texto + (preenchimento * dif)
