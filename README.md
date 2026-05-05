Aplicacao feita em Python para o desafio técnico da unMEP

## Objetivo
Esse teste teve como objetivo analisar a capacidade de trabalhar com dados, aplicar as regras (fazer os tratamentos necessários) e entregar uma solução via Docker.

## Como executar

Na raiz do projeto execute: 
```bash
docker compose up --build
```

## Saida
```text
result.json
```

## O que e calculado

- Total geral de minutos validos
- Total de minutos por tarefa
- Tarefa mais trabalhada
- Percentual de cada tarefa sobre o total geral
- Top 3 tarefas por percentual
- Top 3 funcionarios por minutos trabalhados
- Usuario que trabalhou em mais tarefas distintas
- Quantidade de registros ignorados

## Arquivos do projeto

- `main.py`: Codigo-fonte da aplicacao
- `data.json`: Arquivo de entrada
- `result.json`: Arquivo de saida gerado pela aplicacao
- `Dockerfile`: Definicao da imagem Docker
- `docker-compose.yml`: Execucao da aplicacao via Docker Compose
