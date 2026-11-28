
from pathlib import Path
from hashlib import sha256
from mimetypes import guess_type
from datetime import datetime
import stat


def ler_arquivo(caminho):
    try:
        caminho = Path(caminho).expanduser()

        # Verifica a existência
        if not caminho.exists():
            return {"erro": "Arquivo não encontrado."}

        # Obtém informações do arquivo
        info = caminho.stat()

        if not stat.S_ISREG(info.st_mode):
            return {"erro": "O caminho não é um arquivo válido."}

        # Lê o arquivo em modo binário
        with caminho.open("rb") as arquivo:
            dados = arquivo.read()

        # Analisa o conteúdo
        amostra = dados[:4096]

        try:
            if b"\x00" in amostra:
                raise UnicodeDecodeError(
                    "utf-8", amostra, 0, 1, "Byte nulo encontrado"
                )

            texto = amostra.decode("utf-8")
            texto_legivel = True

        except UnicodeDecodeError:
            texto = None
            texto_legivel = False

        # Identifica o formato provável
        tipo_mime, _ = guess_type(caminho.name)

        # Monta os resultados
        resultado = {
            "nome": caminho.name,
            "caminho": str(caminho.resolve()),
            "extensao": caminho.suffix.lower() or None,

            "tamanho": len(dados),
            "tamanho_kb": round(len(dados) / 1024, 2),

            "tipo_mime": tipo_mime or "Desconhecido",
            "texto_legivel": texto_legivel,

            "sha256": sha256(dados).hexdigest(),

            "preview_hex": dados[:32].hex(),
            "preview_texto": texto[:500] if texto_legivel else None,

            "modificado_em": datetime.fromtimestamp(
                info.st_mtime
            ).isoformat(),

            "dados": dados
        }

        return resultado

    except PermissionError:
        return {"erro": "Sem permissão para acessar o arquivo."}

    except OSError as erro:
        return {"erro": f"Erro ao acessar arquivo: {erro}"}

    except (TypeError, ValueError) as erro:
        return {"erro": f"Caminho inválido: {erro}"}
