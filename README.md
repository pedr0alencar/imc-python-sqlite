# Sistema de IMC com SQLite

Atividade 5 – Linguagens de Programação – Tecnologia em Análise e Desenvolvimento de Sistemas (Grupo Unis).

## Objetivo

Desenvolver uma aplicação Python que calcula o Índice de Massa Corporal (IMC) e armazena os resultados em um banco de dados relacional.

## Funcionalidades

- Cadastro do nome, peso (kg) e altura (m) do paciente.
- Cálculo e classificação do IMC para adultos.
- Armazenamento automático dos resultados em SQLite.
- Consulta ao histórico de cálculos.
- Validação dos dados informados.

## Tecnologias

Python 3 e SQLite (módulo nativo `sqlite3`). Não é necessário instalar bibliotecas adicionais.

## Execução

```bash
python main.py
```

Selecione 1 para cadastrar e calcular o IMC, 2 para consultar o histórico ou 0 para sair. O arquivo `imc.db` é criado automaticamente no primeiro uso, na pasta do programa, e preserva os registros entre execuções.

## Cálculo

IMC = peso / altura².

Exemplo fictício: 70 kg e 1,75 m resultam em IMC de 22,86 (peso normal).

## Banco de dados

A tabela `calculos` armazena ID, nome, peso, altura, IMC, classificação e data do registro (UTC). A criação da tabela é automática, e as inserções utilizam parâmetros SQL.

## Privacidade

Projeto acadêmico para demonstração. Utilize apenas dados fictícios. O banco de dados gerado localmente não deve ser publicado, pois pode conter informações pessoais. A classificação de IMC utilizada é uma referência geral para adultos, não um diagnóstico médico.
