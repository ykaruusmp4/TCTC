# Componentes interativos para conversar com o usuário no terminal:
# bolinha girando (Spinner), barra de progresso, perguntas e campo de senha invisível.

import getpass
import sys
import threading
import time

from . import ansi

# Os 10 desenhos que giram rápido para criar a animação de carregamento
FRAMES_SPINNER = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]


class Spinner:
    # Usa uma 'thread' (linha de execução paralela) para ficar girando a animação
    # enquanto o Python faz algum trabalho pesado sem travar a tela.

    def __init__(self, mensagem: str = "Processando...", cor: str = ansi.CIANO_CLARO):
        self.mensagem = mensagem
        self.cor = cor
        self._rodando = False
        self._thread = None

    def _animar(self):
        # Fica trocando o frame a cada 0.08 segundos na mesma linha do terminal
        i = 0
        while self._rodando:
            frame = FRAMES_SPINNER[i % len(FRAMES_SPINNER)]
            sys.stdout.write(f"{ansi.LIMPAR_LINHA}{self.cor}{frame}{ansi.RESET} {self.mensagem}")
            sys.stdout.flush()
            time.sleep(0.08)
            i += 1

    def iniciar(self):
        # Esconde o cursor piscando e liga a animação em segundo plano
        self._rodando = True
        sys.stdout.write(ansi.ESCONDER_CURSOR)
        self._thread = threading.Thread(target=self._animar, daemon=True)
        self._thread.start()

    def parar(self, mensagem_final: str = ""):
        # Desliga a animação, limpa a linha, devolve o cursor e mostra o aviso final
        self._rodando = False
        if self._thread:
            self._thread.join()
        sys.stdout.write(f"{ansi.LIMPAR_LINHA}{ansi.MOSTRAR_CURSOR}")
        if mensagem_final:
            print(mensagem_final)
        sys.stdout.flush()


def barra_progresso(atual: int, total: int, largura: int = 30, prefixo: str = "") -> None:
    # Desenha uma barra de progresso (ex: [██████░░░░] 60%) sempre atualizando a mesma linha
    pct = min(1.0, atual / total) if total > 0 else 1.0
    preenchido = int(largura * pct)
    barra = f"{ansi.VERDE}{'█' * preenchido}{ansi.CINZA}{'░' * (largura - preenchido)}{ansi.RESET}"
    sys.stdout.write(f"{ansi.LIMPAR_LINHA}{prefixo} [{barra}] {int(pct * 100):>3}%")
    if atual >= total:
        sys.stdout.write("\n")  # Só pula de linha quando chega em 100%
    sys.stdout.flush()


def perguntar(texto: str, padrao: str = "", cor: str = ansi.CIANO_CLARO) -> str:
    # Faz uma pergunta e espera o usuário digitar. Se ele só der Enter vazio, usa o valor 'padrao'.
    sufixo = f" {ansi.CINZA}[{padrao}]{ansi.RESET}" if padrao else ""
    resp = input(f"{cor}?{ansi.RESET} {texto}{sufixo}: ").strip()
    return resp if resp else padrao


def confirmar(texto: str, padrao: bool = False) -> bool:
    # Faz uma pergunta de Sim ou Não e devolve True (Sim) ou False (Não)
    dica = "S/n" if padrao else "s/N"
    resp = input(f"{ansi.AMARELO}?{ansi.RESET} {texto} {ansi.CINZA}[{dica}]{ansi.RESET}: ").strip().lower()
    if not resp:
        return padrao
    return resp in ("s", "sim", "y", "yes")


def senha(texto: str = "Senha") -> str:
    # Pede uma senha sem mostrar o que está sendo digitado (nem asteriscos aparecem, igual no Linux)
    return getpass.getpass(f"{ansi.MAGENTA}*{ansi.RESET} {texto}: ")
