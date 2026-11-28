"""Componentes para exibir dados estruturados: badges, chave-valor, tabelas e hexdump."""

from collections.abc import Sequence

from . import ansi
from .texto import largura_visual, pad


def badge(texto: str, cor_texto: str = ansi.BRANCO_CLARO, cor_fundo: str = ansi.AZUL) -> str:
    """Cria uma etiqueta destacada em negrito com cor de fundo (ex: ' OK ', ' TEP ')."""
    return f"{cor_fundo}{cor_texto}{ansi.NEGRITO} {texto} {ansi.RESET}"


def kv(chave: str, valor: str, largura: int = 40, cor_chave: str = ansi.CIANO, cor_pontos: str = ansi.CINZA) -> str:
    """Formata um par 'Chave ........ Valor' alinhado dentro de 'largura' caracteres."""
    c_fmt = f"{cor_chave}{chave}{ansi.RESET}"
    espaco_pontos = max(2, largura - largura_visual(c_fmt) - largura_visual(valor) - 2)
    pontos = f"{cor_pontos}{'.' * espaco_pontos}{ansi.RESET}"
    return f"{c_fmt} {pontos} {valor}"


def tabela(cabecalhos: Sequence[str], linhas: Sequence[Sequence[str]], cor_borda: str = ansi.CINZA) -> str:
    """
    Monta uma tabela com bordas simples e colunas auto-ajustadas.
    Suporta células com cores ANSI sem desalinhar as colunas.
    """
    todas = [cabecalhos, *linhas]
    num_cols = len(cabecalhos)

    # Descobre a maior largura visual de cada coluna
    larguras = [max(largura_visual(str(linha[i])) for linha in todas if i < len(linha)) for i in range(num_cols)]

    def formatar_linha(itens: Sequence[str], negrito: bool = False) -> str:
        celulas = []
        for i in range(num_cols):
            val = str(itens[i]) if i < len(itens) else ""
            if negrito:
                val = f"{ansi.NEGRITO}{val}{ansi.RESET}"
            celulas.append(" " + pad(val, larguras[i]) + " ")
        sep = f"{cor_borda}│{ansi.RESET}"
        return f"{sep}{sep.join(celulas)}{sep}"

    topo = f"{cor_borda}┌{'┬'.join('─' * (w + 2) for w in larguras)}┐{ansi.RESET}"
    meio = f"{cor_borda}├{'┼'.join('─' * (w + 2) for w in larguras)}┤{ansi.RESET}"
    base = f"{cor_borda}└{'┴'.join('─' * (w + 2) for w in larguras)}┘{ansi.RESET}"

    saida = [topo, formatar_linha(cabecalhos, negrito=True), meio]
    for linha in linhas:
        saida.append(formatar_linha(linha))
    saida.append(base)

    return "\n".join(saida)


def hexdump(dados: bytes, limite: int = 64, por_linha: int = 8) -> str:
    """
    Exibe uma prévia hexadecimal + ASCII de um objeto 'bytes' (até 'limite' bytes).
    Útil para inspecionar cabeçalhos e conteúdo binário de arquivos.
    """
    trecho = dados[:limite]
    linhas_saida = []

    for offset in range(0, len(trecho), por_linha):
        bloco = trecho[offset : offset + por_linha]
        col_offset = f"{ansi.CINZA}{offset:04x}{ansi.RESET}"

        hex_partes = []
        ascii_partes = []
        for b in bloco:
            if b == 0:
                hex_partes.append(f"{ansi.CINZA}00{ansi.RESET}")
            else:
                hex_partes.append(f"{ansi.CIANO_CLARO}{b:02x}{ansi.RESET}")

            # Mostra o caractere se for imprimível na tabela ASCII, senão mostra '.'
            ch = chr(b) if 32 <= b <= 126 else "."
            cor_ch = ansi.BRANCO if ch != "." else ansi.CINZA
            ascii_partes.append(f"{cor_ch}{ch}{ansi.RESET}")

        faltando = por_linha - len(bloco)
        hex_str = " ".join(hex_partes) + ("   " * faltando)
        ascii_str = "".join(ascii_partes)

        linhas_saida.append(f"{col_offset}  {hex_str}  {ansi.CINZA}│{ansi.RESET} {ascii_str}")

    if len(dados) > limite:
        linhas_saida.append(f"{ansi.CINZA}... (+{len(dados) - limite} bytes){ansi.RESET}")

    return "\n".join(linhas_saida)
