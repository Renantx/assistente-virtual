# Passo a Passo de Execução

## Setup do Ollama

```bash
# 1. Instalar Ollama (https://ollama.com)
# 2. Baixar um modelo
ollama pull llama3.2

# 3. Testar se funciona
ollama run llama3.2 "Olá!"
```

## Código Completo

Todo o código-fonte está no arquivo `app.py`.

## Como Rodar

```bash
# 1. Entrar na pasta do projeto
cd projeto

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Garantir que Ollama está rodando
ollama serve

# 4. Rodar o app (em outro terminal)
streamlit run src/app.py
```

## Perguntas para Testar

1. "O que é recursão?"
2. "O que devo estudar hoje?"
3. "Me explica SQL JOINs"
4. "Resolve minha lista de exercícios" (deve recusar e orientar)
5. "Quando é a prova de Cálculo 3?" (deve admitir que não tem a informação)

## Evidência de Execução

> Adicione aqui um print da tela após rodar o app com sucesso.
