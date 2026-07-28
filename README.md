
# 📊 Análise de Feedbacks da Google Play Store com ETL, Power Query e IA

Projeto desenvolvido para demonstrar um pipeline de coleta, tratamento e análise de comentários da Google Play Store utilizando Python, Power Query e Inteligência Artificial.

O objetivo é transformar avaliações de usuários em **insights estratégicos** para apoiar decisões de produto e melhoria da experiência do cliente (Customer Experience - CX).

---

## Objetivos

- Extrair comentários da Google Play Store.
- Realizar um processo de ETL para obtenção dos dados.
- Limpar e preparar os dados utilizando Power Query.
- Utilizar Engenharia de Prompt para analisar os comentários.
- Comparar os resultados obtidos por diferentes modelos de IA.

---

## Tecnologias Utilizadas

- Python
- Pandas
- Google Play Scraper
- Excel
- Power Query
- Markdown
- Inteligência Artificial (ChatGPT, Claude e GitHub Copilot)

---

## Estrutura do Projeto

```
FeedBack_Back_DataAnalisys/
│
├── ETL/
│   ├── extractData.py
│   ├── pr_bradesco_ps.csv
│   └── pr_bradesco_limpo.xlsx
│
├── Prompts/
│   ├── 001_prompt_dataAnalytics.txt
│   └── PrompRefinadoIA.md
│
├── Resultados/
│   ├── Rlt_Analise_ChatGPT.md
│   ├── Rlt_Analise_Claude.md
│   └── Rlt_Analise_Copilot.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Pipeline do Projeto

```text
Google Play Store
        │
        ▼
Extração dos comentários
(Python + Google Play Scraper)
        │
        ▼
Arquivo CSV
        │
        ▼
Tratamento dos dados
(Power Query)
        │
        ▼
Base limpa (Excel)
        │
        ▼
Prompt de Engenharia de Dados
        │
        ▼
Análise por diferentes modelos de IA
        │
        ├── ChatGPT
        ├── Claude
        └── GitHub Copilot
```

---

## ETL

A etapa de ETL realiza a extração dos comentários da Google Play Store utilizando Python e a biblioteca **google-play-scraper**, gerando um arquivo CSV contendo os dados brutos para posterior tratamento.

---

## Tratamento dos Dados

Após a extração, os dados são tratados no **Power Query**, onde são removidas informações irrelevantes, corrigidos tipos de dados e mantidas apenas as colunas necessárias para análise.

---

## Engenharia de Prompt

Foi desenvolvido um prompt específico para que diferentes modelos de IA atuassem como um Analista de Dados especializado em Customer Experience (CX), identificando:

- Principais temas recorrentes;
- Problemas mais relevantes;
- Impacto para o usuário;
- Oportunidades de melhoria;
- Priorização das demandas;
- Avaliação das respostas do banco.

O prompt utilizado está disponível em:

📄 **[Prompts/PrompRefinadoIA.md](Prompts/PrompRefinadoIA.md)**

---

# Resultados

As análises geradas por cada IA podem ser consultadas abaixo.

| Modelo         | Resultado                                                             |
| -------------- | --------------------------------------------------------------------- |
| ChatGPT        | [Resultados/Rlt_Analise_ChatGPT.md](Resultados/Rlt_Analise_ChatGPT.md) |
| Claude         | [Resultados/Rlt_Analise_Claude.md](Resultados/Rlt_Analise_Claude.md)   |
| GitHub Copilot | [Resultados/Rlt_Analise_Copilot.md](Resultados/Rlt_Analise_Copilot.md) |

---

## Possíveis Evoluções

- Dashboard em Power BI.
- Análise de Sentimentos.
- Clusterização de comentários.
- Extração automática para múltiplos aplicativos.
- Automatização do pipeline.
- Comparação entre diferentes bancos.
- Geração automática de relatórios em PDF.

---

## Autor

**Alan Rodrigues Monteiro Matias**

Projeto desenvolvido para fins de estudo, portfólio e prática em Engenharia de Dados, ETL, Análise de Dados e Inteligência Artificial.
