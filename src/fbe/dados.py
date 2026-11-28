# Ferramentas para mostrar informações organizadas: etiquetas (badges), tabelas e hexdump.

from collections.abc import Sequence

from . import ansi
from .texto import largura_visual, pad


def badge(texto: str, cor_texto: str = ansi.BRANCO_CLARO, cor_fundo: str = ansi.AZUL) -> str:
    # Cria uma etiquetinha colorida com fundo sólido e letra em negrito (tipo " OK " ou " TEP ")
    return f"{cor_fundo}{cor_texto}{ansi.NEGRITO} {texto} {ansi.RESET}"


def kv(chave: str, valor: str, largura: int = 40, cor_chave: str = ansi.CIANO, cor_pontos: str = ansi.CINZA) -> str:
    # Formata uma linha estilo índice de livro: "Tamanho ............ 15 KB"
    c_fmt = f"{cor_chave}{chave}{ansi.RESET}"
    espaco_pontos = max(2, largura - largura_visual(c_fmt) - largura_visual(valor) - 2)
    pontos = f"{cor_pontos}{'.' * espaco_pontos}{ansi.RESET}"
    return f"{c_fmt} {pontos} {valor}"


def tabela(cabecalhos: Sequence[str], linhas: Sequence[Sequence[str]], cor_borda: str = ansi.CINZA) -> str:
    # Desenha uma tabela completa. Mede automaticamente a maior palavra de cada coluna
    # para deixar tudo alinhado mesmo quando as células têm cores ANSI.
    todas = [cabecalhos, *linhas]
    num_cols = len(cabecalhos)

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
    # Mostra os bytes puros de um arquivo em formato hexadecimal (ex: 4f 69)
    # ao lado da tradução em letras ASCII, igual programas de engenharia reversa.
    trecho = dados[:limite]
    linhas_saida = []

    for offset in range(0, len(trecho), por_linha):
        bloco = trecho[offset : offset + por_linha]
        col_offset = f"{ansi.CINZA}{offset:04x}{ansi.RESET}"  # Posição do byte no arquivo

        hex_partes = []
        ascii_partes = []
        for b in bloco:
            # Byte zero (00) fica cinza; qualquer outro byte fica azul claro
            if b == 0:
                hex_partes.append(f"{ansi.CINZA}00{ansi.RESET}")
            else:
                hex_partes.append(f"{ansi.CIANO_CLARO}{b:02x}{ansi.RESET}")

            # Se o byte for uma letra/símbolo legível (entre 32 e 126), mostra ela; senão, põe um ponto '.'
            ch = chr(b) if 32 <= b <= 126 else "."
            cor_ch = ansi.BRANCO if ch != "." else ansi.CINZA
            ascii_partes.append(f"{cor_ch}{ch}{ansi.RESET}")

        faltando = por_linha - len(bloco)
        hex_str = " ".join(hex_partes) + ("   " * faltando)
        ascii_str = "".join(ascii_partes)

        linhas_saida.append(f"{col_offset}  {hex_str}  {ansi.CINZA}│{ansi.RESET} {ascii_str}")

    # Se o arquivo for maior que o limite mostrado, avisa quantos bytes ficaram de fora
    if len(dados) > limite:
        linhas_saida.append(f"{ansi.CINZA}... (+{len(dados) - limite} bytes){ansi.RESET}")

    return "\n".join(linhas_saida)
