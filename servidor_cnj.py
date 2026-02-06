import requests
from fastmcp import FastMCP

servidor_mcp = FastMCP("mcp-cnj")

# =========================
# CLASSES PROCESSUAIS
# =========================
@servidor_mcp.tool()
def listar_classes_processuais() -> str:
    """
    Retorna a lista pública de classes processuais do CNJ
    """
    url = "https://www.cnj.jus.br/sgt/consulta_publica_classes.php"
    response = requests.get(url, timeout=10)
    return response.text


# =========================
# MATÉRIAS PROCESSUAIS
# =========================
@servidor_mcp.tool()
def listar_materias_processuais() -> str:
    """
    Retorna a lista pública de matérias processuais do CNJ
    """
    url = "https://www.cnj.jus.br/sgt/consulta_publica_materias.php"
    response = requests.get(url, timeout=10)
    return response.text


if __name__ == "__main__":
    servidor_mcp.run(transport="sse")
