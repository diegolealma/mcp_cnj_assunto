import asyncio
import os
from dotenv import load_dotenv

from fastmcp import Client
from openai import OpenAI
from groq import Groq

# =========================
# ENV
# =========================
load_dotenv()

OPENAI_API_KEY = os.getenv("CHAVE_API_OPENAI")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# =========================
# MCP
# =========================
cliente_mcp = Client("http://localhost:8000/sse")

# =========================
# LLM CLIENTS
# =========================
openai_client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


# =========================
# LLM ROUTER
# =========================
def gerar_resposta_llm(provider: str, messages: list[dict]) -> str:
    if provider == "openai":
        response = openai_client.responses.create(
            model="gpt-4o-mini",
            input=messages
        )
        return response.output_text

    if provider == "groq":
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.3
        )
        return response.choices[0].message.content

    raise ValueError("Provider inválido")


# =========================
# MAIN FLOW
# =========================
async def consultar_assunto_processual(assunto: str, provider: str):
    async with cliente_mcp:
        classes = await cliente_mcp.call_tool(
            "listar_classes_processuais",
            arguments={}
        )

        materias = await cliente_mcp.call_tool(
            "listar_materias_processuais",
            arguments={}
        )

        messages = [
            {
                "role": "system",
                "content": (
                    "Você é um assistente que ajuda a entender a classificação "
                    "processual com base em dados oficiais do CNJ. "
                    "Não forneça aconselhamento jurídico."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Assunto processual:\n{assunto}\n\n"
                    f"Lista de classes processuais (CNJ):\n{classes.data}\n\n"
                    f"Lista de matérias processuais (CNJ):\n{materias.data}\n\n"
                    "Explique, de forma conceitual e resumida, qual classe e matéria "
                    "podem se relacionar com esse assunto e por quê."
                    f"Configuração: Classe->Matéria->Assunto"
                )
            }
        ]

        resposta = gerar_resposta_llm(provider, messages)

        print("\n=== RESPOSTA ===\n")
        print(resposta)


# =========================
# ENTRYPOINT
# =========================
if __name__ == "__main__":
    asyncio.run(
        consultar_assunto_processual(
            assunto="Cobrança de dívida decorrente de contrato de prestação de serviços",
            provider="openai"  # ou "groq"
        )
    )
