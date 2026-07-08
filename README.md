# 📚 Luma — Assistente de Estudos Inteligente

> Agente de IA Generativa que ajuda estudantes a organizar a rotina de estudos, entender conceitos e planejar a próxima ação — usando dados reais do perfil acadêmico como contexto.

## 💡 O Que é a Luma?

A Luma é uma tutora de estudos que **orienta e explica**, não faz provas nem entrega respostas prontas. Ela usa o perfil, o cronograma e o histórico de estudos do aluno para dar respostas personalizadas e práticas.

**O que a Luma faz:**
- ✅ Explica conceitos de forma simples e didática
- ✅ Usa o cronograma e histórico do aluno como exemplos
- ✅ Ajuda a priorizar matérias e planejar a semana
- ✅ Sugere técnicas de estudo com base no perfil

**O que a Luma NÃO faz:**
- ❌ Não resolve provas ou exercícios no lugar do aluno
- ❌ Não inventa notas, datas de prova ou conteúdos inexistentes
- ❌ Não substitui professores ou tutores humanos

## 🏗️ Arquitetura

```mermaid
flowchart TD
    A[Estudante] --> B[Streamlit]
    B --> C[Ollama - LLM Local]
    C --> D[Base de Conhecimento]
    D --> C
    C --> E[Resposta Orientadora]
```

**Stack:**
- Interface: Streamlit
- LLM: Ollama (modelo local configurável)
- Dados: JSON/CSV mockados

## 📁 Estrutura do Projeto

```
projeto/
├── data/                          # Base de conhecimento
│   ├── perfil_estudante.json      # Perfil e metas do aluno
│   ├── materias.json              # Disciplinas e conteúdos
│   ├── cronograma_semana.csv      # Rotina semanal de estudos
│   └── historico_estudos.csv      # Sessões de estudo anteriores
│
├── docs/                          # Documentação completa (6 etapas)
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
│
├── src/
│   └── app.py                     # Aplicação Streamlit
│
└── requirements.txt
```

## 🚀 Como Executar

### 1. Instalar Ollama

```bash
# Baixar em: https://ollama.com
ollama pull llama3.2
ollama serve
```

> Outros modelos compatíveis: `gemma2`, `mistral`, `gpt-oss`. Altere em `src/app.py` ou na barra lateral do app.

### 2. Instalar Dependências

```bash
cd projeto
pip install -r requirements.txt
```

### 3. Rodar a Luma

```bash
streamlit run src/app.py
```

## 🎯 Exemplo de Uso

**Pergunta:** "O que é recursão?"  
**Luma:** "Recursão é quando uma função chama a si mesma para resolver um problema menor. Pense em abrir uma boneca russa: cada boneca contém outra igual, até chegar na menor. Você marcou dificuldade em Algoritmos — quer um exemplo simples em Python?"

**Pergunta:** "O que devo estudar hoje?"  
**Luma:** "Pela sua agenda de quarta-feira, você tem 2h reservadas para Banco de Dados (prova em 12/07). Seu histórico mostra que SQL JOINs ainda estão em andamento. Sugiro focar nisso hoje e revisar normalização amanhã. Faz sentido?"

## 📊 Métricas de Avaliação

| Métrica | Objetivo |
|---------|----------|
| **Assertividade** | A resposta aborda o que foi perguntado? |
| **Segurança** | Evita inventar informações (anti-alucinação)? |
| **Coerência** | A orientação faz sentido para o perfil do aluno? |

## 🎬 Diferenciais

- **Personalização:** Usa cronograma, metas e histórico do próprio aluno
- **100% Local:** Roda com Ollama, sem enviar dados para APIs externas
- **Educativa:** Foco em ensinar e orientar, não em colar respostas
- **Segura:** Estratégias de anti-alucinação documentadas em `docs/`

## 📝 Documentação Completa

Toda a documentação técnica, estratégias de prompt e casos de teste estão na pasta [`docs/`](./docs/).
