from collections.abc import Sequence

from fbe import ansi
from fbe.texto import largura_terminal, largura_visual, pad

BORDAS = {
    "arredondada": ("╭", "╮", "╰", "╯", "─", "│"),
    "simples": ("┌", "┐", "└", "┘", "─", "│"),
    "dupla": ("╔", "╗", "╚", "╝", "═", "║"),
}


def separador(titulo: str = "", cor: str = ansi.CINZA, char: str = "─", largura: int | None = None) -> str:
    total = largura or largura_terminal()
    if not titulo:
        return f"{cor}{char * total}{ansi.RESET}"

    bloco_titulo = f" {titulo} "
    sobra = max(0, total - largura_visual(bloco_titulo) - 2)
    return f"{cor}{char * 2}{ansi.RESET}{bloco_titulo}{cor}{char * sobra}{ansi.RESET}"


def caixa(
    conteudo: str | Sequence[str],
    titulo: str = "",
    estilo: str = "arredondada",
    cor_borda: str = ansi.CIANO,
) -> str:
    linhas = conteudo.splitlines() if isinstance(conteudo, str) else conteudo
    cse, csd, cie, cid, h, v = BORDAS.get(estilo, BORDAS["arredondada"])

    maior_linha = max((largura_visual(l) for l in linhas), default=0)
    largura_titulo = largura_visual(titulo) + 2 if titulo else 0
    largura_interna = max(maior_linha, largura_titulo) + 2

    if titulo:
        t_fmt = f" {titulo} "
        barra_topo = f"{h}{t_fmt}{h * max(0, largura_interna - largura_visual(t_fmt) - 1)}"
    else:
        barra_topo = h * largura_interna

    topo = f"{cor_borda}{cse}{barra_topo}{csd}{ansi.RESET}"
    fundo = f"{cor_borda}{cie}{h * largura_interna}{cid}{ansi.RESET}"

    corpo = []
    for linha in linhas:
        miolo = pad(linha, largura_interna - 2)
        corpo.append(f"{cor_borda}{v}{ansi.RESET} {miolo} {cor_borda}{v}{ansi.RESET}")

    return "\n".join([topo, *corpo, fundo])
