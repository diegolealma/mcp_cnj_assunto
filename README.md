# ⚖️ MCP – Assistente de Classificação Processual (CNJ)

Este projeto demonstra o uso de **MCP (Model Context Protocol)** para integrar **dados públicos oficiais do CNJ** e utilizá-los como contexto para uma **LLM (OpenAI ou Groq)** gerar explicações em linguagem natural sobre **classificação processual**.

O foco não é automatizar decisões jurídicas, mas **orientar conceitualmente**, de forma segura e transparente.

---

## 🧠 Visão Geral

A aplicação é dividida em dois componentes principais:

- **Servidor MCP**
  - Integra dados públicos do CNJ
  - Encapsula sistemas governamentais legados
  - Expõe ferramentas reutilizáveis (`tools`)

- **Cliente**
  - Consome essas ferramentas
  - Envia os dados para uma LLM
  - Gera explicações claras e acessíveis

Essa separação segue boas práticas de engenharia de IA, mantendo controle, segurança e flexibilidade.

---

## 📚 Fontes de Dados

Os dados utilizados são públicos e oficiais:

- Classes Processuais – CNJ  
  https://www.cnj.jus.br/sgt/consulta_publica_classes.php

- Matérias Processuais – CNJ  
  https://www.cnj.jus.br/sgt/consulta_publica_materias.php

---

## 🏗️ Arquitetura

Usuário
↓
Cliente (LLM + Orquestração)
↓
Servidor MCP
↓
CNJ (dados públicos)


- O **servidor MCP** nunca usa LLM
- A **LLM nunca acessa o CNJ diretamente**
- O cliente coordena tudo

---

## 📁 Estrutura do Projeto

.
├── servidor_cnj.py # Servidor MCP (CNJ)
├── cliente_cnj.py # Cliente MCP + LLM
├── requirements.txt # Dependências
├── .env.example # Exemplo de variáveis de ambiente
└── README.md


---

## ⚙️ Requisitos

- Python **3.10+**
- Chave de API de pelo menos um provedor de LLM:
  - OpenAI **ou**
  - Groq

---

## ⬇️ Clonando o Repositório


git clone https://github.com/diegolealma/mcp_cnj_assunto.git
cd mcp_cnj_assunto

## 🐍 Criação do Ambiente Virtual

### Windows

python -m venv .venv
.venv\Scripts\activate

Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
📦 Instalação das Dependências
Crie o arquivo requirements.txt com:

fastmcp
requests
python-dotenv
openai
groq
Instale com:

pip install -r requirements.txt
🔑 Configuração das Variáveis de Ambiente
Crie um arquivo .env na raiz do projeto:

# OpenAI (opcional)
CHAVE_API_OPENAI=sua_chave_aqui

# Groq (opcional)
GROQ_API_KEY=sua_chave_aqui
👉 Você pode usar OpenAI ou Groq
👉 Não é necessário ter ambos

▶️ Como Executar o Projeto
1️⃣ Iniciar o servidor MCP
python servidor_cnj.py
O servidor ficará disponível em:

http://localhost:8000/sse
2️⃣ Executar o cliente
Em outro terminal (com o ambiente virtual ativo):

python cliente_cnj.py
O cliente irá:

Buscar classes processuais do CNJ

Buscar matérias processuais do CNJ

Enviar tudo para a LLM

Gerar uma explicação conceitual baseada no assunto informado

🧪 Exemplo de Uso
Entrada:

Cobrança de dívida decorrente de contrato de prestação de serviços
Saída (resumida):

Esse tipo de demanda costuma se relacionar à classe processual X,
dentro da matéria Y, pois envolve obrigação contratual...
⚠️ Aviso Importante
Este projeto:

❌ Não fornece aconselhamento jurídico

❌ Não substitui profissionais do Direito

✅ Apenas explica conceitos com base em dados públicos

🎯 Objetivo do Projeto
Demonstrar:

Integração com sistemas governamentais

Uso responsável de LLMs

Arquitetura MCP aplicada

Separação clara de responsabilidades

Reaproveitamento arquitetural entre domínios distintos

🚀 Possíveis Evoluções
Estruturação dos dados do CNJ em JSON

Filtro e busca por palavras-chave

Interface web

Consulta com Regimento do Tribunal de atuação

📄 Licença
Projeto livre para fins educacionais, estudo e demonstração técnica.
