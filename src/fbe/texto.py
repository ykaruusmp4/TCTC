import re
import shutil

_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")


def strip_ansi(texto: str) -> str:
    return _ANSI_RE.sub("", texto)


def largura_visual(texto: str) -> int:
    return len(strip_ansi(texto))


def largura_terminal(padrao: int = 80) -> int:
    return shutil.get_terminal_size((padrao, 24)).columns


def truncar(texto: str, max_largura: int) -> str:
    if largura_visual(texto) <= max_largura:
        return texto
    limpo = strip_ansi(texto)
    return limpo[: max(0, max_largura - 3)] + "..."


def pad(texto: str, largura: int, alinhamento: str = "esq", preenchimento: str = " ") -> str:
    dif = max(0, largura - largura_visual(texto))
    if alinhamento == "dir":
        return (preenchimento * dif) + texto
    if alinhamento == "centro":
        esq = dif // 2
        dir_ = dif - esq
        return (preenchimento * esq) + texto + (preenchimento * dir_)
    return texto + (preenchimento * dif)
