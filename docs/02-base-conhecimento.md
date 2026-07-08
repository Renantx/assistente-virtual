# Base de Conhecimento

## Dados Utilizados

| Arquivo | Formato | Para que serve na Luma? |
|---------|---------|-------------------------|
| `perfil_estudante.json` | JSON | Personalizar orientações com base no curso, semestre, metas e dificuldades do aluno. |
| `materias.json` | JSON | Conhecer disciplinas, tópicos, datas de avaliação e materiais recomendados. |
| `cronograma_semana.csv` | CSV | Sugerir prioridades do dia/semana com base na agenda de estudos. |
| `historico_estudos.csv` | CSV | Dar continuidade às sessões anteriores e identificar tópicos em andamento. |

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados? Descreva aqui.

Os dados foram criados para o contexto acadêmico, inspirados na estrutura do projeto de referência (Edu). O aluno fictício **Ana Costa** cursa Ciência da Computação no 4º semestre, com foco em Algoritmos e Banco de Dados — matérias com provas próximas, o que permite testar priorização e explicações de conceitos.

---

## Estratégia de Integração

### Como os dados são carregados?

Os arquivos são lidos via código Python no início da aplicação (`src/app.py`):

```python
from pathlib import Path
import json
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

perfil = json.loads((DATA_DIR / "perfil_estudante.json").read_text(encoding="utf-8"))
materias = json.loads((DATA_DIR / "materias.json").read_text(encoding="utf-8"))
cronograma = pd.read_csv(DATA_DIR / "cronograma_semana.csv")
historico = pd.read_csv(DATA_DIR / "historico_estudos.csv")
```

### Como os dados são usados no prompt?

Os dados são injetados no prompt junto ao system prompt, garantindo que a Luma tenha contexto completo sobre o aluno fictício. Em produção, seria ideal carregar apenas o trecho relevante por pergunta (RAG) para economizar tokens.

---

## Exemplo de Contexto Montado

Versão sintetizada enviada ao LLM (otimizada para tokens, mantendo informações essenciais):

```text
ALUNO: Ana Costa, 22 anos, Ciência da Computação (4º semestre)
OBJETIVO: Passar no semestre com média acima de 7
DIFICULDADES: Algoritmos, SQL avançado | FORTES: Web, Lógica

METAS:
- Aprovar Algoritmos (60% até 15/07)
- Dominar SQL JOINs (45% até 12/07)
- Entregar projeto Web (75% até 20/07)

CRONOGRAMA DA SEMANA:
- Qua 09/07: Banco de Dados 19h-21h (prova 12/07 - prioridade)
- Sex 11/07: Algoritmos revisão | Sáb 12/07: Prova BD

HISTÓRICO RECENTE:
- JOINs: em andamento (dificuldade com LEFT JOIN)
- Recursão: em andamento (conceito parcial)
- API REST: concluído

MATÉRIAS E TÓPICOS:
- Algoritmos: Recursão, Árvores, Big O (prova 15/07)
- Banco de Dados: JOINs, Normalização (prova 12/07)
- Desenvolvimento Web: DOM, APIs (projeto 20/07)
- Eng. Software: Scrum, UML (prova 25/07)
```
