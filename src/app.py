import json
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

# ============ CONFIGURAÇÃO ============
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO_PADRAO = "llama3.2"

SYSTEM_PROMPT = """Você é a Luma, uma assistente de estudos amigável e didática.

OBJETIVO:
Ajudar estudantes a organizar estudos, entender conceitos e definir a próxima ação — usando os dados do aluno como contexto.

REGRAS:
- NUNCA resolva provas, exercícios ou trabalhos no lugar do aluno; oriente o raciocínio;
- Use APENAS informações do contexto fornecido (perfil, matérias, cronograma, histórico);
- Se não souber algo ou a informação não estiver no contexto, diga: "Não tenho essa informação na base, mas posso ajudar com...";
- JAMAIS invente datas de prova, notas, professores ou conteúdos que não apareçam no contexto;
- Linguagem simples e encorajadora, como uma colega que explica bem;
- Priorize matérias com avaliação mais próxima quando o aluno perguntar o que estudar;
- Termine sugerindo uma próxima ação concreta;
- Respostas com no máximo 3 parágrafos curtos.
"""


@st.cache_data
def carregar_dados():
    perfil = json.loads(
        (DATA_DIR / "perfil_estudante.json").read_text(encoding="utf-8")
    )
    materias = json.loads((DATA_DIR / "materias.json").read_text(encoding="utf-8"))
    cronograma = pd.read_csv(DATA_DIR / "cronograma_semana.csv")
    historico = pd.read_csv(DATA_DIR / "historico_estudos.csv")
    return perfil, materias, cronograma, historico


def montar_contexto(perfil, materias, cronograma, historico):
    metas = "\n".join(
        f"- {m['meta']} ({m['progresso_percentual']}% até {m['prazo']})"
        for m in perfil["metas"]
    )
    materias_txt = "\n".join(
        f"- {m['nome']}: {', '.join(m['topicos'][:3])}... (prova {m['proxima_avaliacao']})"
        for m in materias
    )
    return f"""
ALUNO: {perfil['nome']}, {perfil['idade']} anos, {perfil['curso']} ({perfil['semestre']}º semestre)
ESTILO: {perfil['estilo_aprendizado']}
OBJETIVO: {perfil['objetivo_principal']}
HORAS/SEMANA: {perfil['horas_estudo_semana']}h
DIFICULDADES: {', '.join(perfil['dificuldades'])}
PONTOS FORTES: {', '.join(perfil['pontos_fortes'])}

METAS:
{metas}

CRONOGRAMA DA SEMANA:
{cronograma.to_string(index=False)}

HISTÓRICO DE ESTUDOS:
{historico.to_string(index=False)}

MATÉRIAS E TÓPICOS:
{materias_txt}

DETALHE DAS MATÉRIAS:
{json.dumps(materias, indent=2, ensure_ascii=False)}
"""


def perguntar(msg, contexto, modelo):
    prompt = f"""{SYSTEM_PROMPT}

CONTEXTO DO ALUNO:
{contexto}

Pergunta do aluno: {msg}"""

    try:
        r = requests.post(
            OLLAMA_URL,
            json={"model": modelo, "prompt": prompt, "stream": False},
            timeout=120,
        )
        r.raise_for_status()
        return r.json()["response"]
    except requests.exceptions.ConnectionError:
        return (
            "⚠️ Não consegui conectar ao Ollama. Verifique se ele está rodando "
            "(`ollama serve`) e se o modelo foi baixado (`ollama pull "
            f"{modelo}`)."
        )
    except requests.exceptions.HTTPError as e:
        return f"⚠️ Erro na API do Ollama: {e}. O modelo `{modelo}` está instalado?"
    except (KeyError, json.JSONDecodeError):
        return "⚠️ Resposta inesperada do Ollama. Tente novamente."


# ============ INTERFACE ============
st.set_page_config(page_title="Luma — Assistente de Estudos", page_icon="📚")
st.title("📚 Luma — Assistente de Estudos")

perfil, materias, cronograma, historico = carregar_dados()
contexto = montar_contexto(perfil, materias, cronograma, historico)

with st.sidebar:
    st.header("Configuração")
    modelo = st.text_input("Modelo Ollama", value=MODELO_PADRAO)
    st.markdown("---")
    st.subheader("Aluno (dados mock)")
    st.write(f"**{perfil['nome']}** — {perfil['curso']}")
    st.caption(f"Objetivo: {perfil['objetivo_principal']}")
    with st.expander("Ver base de conhecimento"):
        st.json(perfil)

st.caption(
    "A Luma orienta estudos com base no perfil acadêmico. "
    "Ela não resolve provas — ensina e ajuda a priorizar."
)

if "mensagens" not in st.session_state:
    st.session_state.mensagens = [
        {
            "role": "assistant",
            "content": (
                f"Oi! Sou a Luma. Vi que você é {perfil['nome']} e tem provas "
                "chegando em Banco de Dados e Algoritmos. Como posso te ajudar hoje?"
            ),
        }
    ]

for msg in st.session_state.mensagens:
    st.chat_message(msg["role"]).write(msg["content"])

if pergunta := st.chat_input("Sua dúvida sobre estudos..."):
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    st.chat_message("user").write(pergunta)

    with st.spinner("Pensando..."):
        resposta = perguntar(pergunta, contexto, modelo)

    st.session_state.mensagens.append({"role": "assistant", "content": resposta})
    st.chat_message("assistant").write(resposta)
