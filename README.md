
# Roadcast

**Previsão de Ocorrência de Sinistros em Rodovias Federais Brasileiras com Técnicas de Machine Learning**

![Python](https://img.shields.io/badge/Python-3.11.2-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-Classification-006600)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)

## Sobre o projeto

O Roadcast é um projeto de pesquisa desenvolvido como Trabalho de Conclusão de Curso (TCC) do Bacharelado em Ciência de Dados para Negócios da Universidade Federal da Paraíba (UFPB).

O projeto investiga a capacidade de modelos de Machine Learning de prever a ocorrência diária de sinistros registrados em rodovias federais brasileiras, utilizando dados históricos disponibilizados pela Polícia Rodoviária Federal (PRF).

O problema é estruturado como uma tarefa de classificação binária, cuja unidade de análise corresponde à combinação entre unidade federativa, rodovia federal e dia (UF × BR × dia).

Além do desempenho preditivo, o estudo investiga a contribuição dos atributos, a calibração das probabilidades, a heterogeneidade entre rodovias e as limitações da previsão temporal.

## Objetivos

- Construir uma base de dados histórica consolidada e estruturada para modelagem preditiva.
- Estimar a probabilidade diária de ocorrência de pelo menos um sinistro registrado por combinação UF × BR.
- Comparar modelos de Machine Learning com um baseline histórico.
- Avaliar o desempenho dos modelos em diferentes perfis de frequência de sinistros.
- Investigar a importância, a redundância e a contribuição preditiva dos atributos.
- Disponibilizar um pipeline experimental documentado e reproduzível.

## Dados

Os dados utilizados são provenientes do portal de Dados Abertos da Polícia Rodoviária Federal, na modalidade de registros agrupados por ocorrência.

**Fonte:** [Dados Abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf)

### Caracterização da base

| Indicador | Valor |
|---|---:|
| Período dos dados originais | 2017–2025 |
| Registros consolidados | 632.713 |
| Período de modelagem | 2018–2025 |
| Combinações UF × BR | 230 |
| Dias analisados | 2.922 |
| Observações do painel diário | 672.060 |
| Observações positivas | 228.575 |
| Observações negativas | 443.485 |
| Proporção da classe positiva | 34,01% |
| Atributos preditivos originais | 19 |

Os registros de 2017 são utilizados para definir o universo de rodovias elegíveis e inicializar os atributos históricos necessários à modelagem a partir de janeiro de 2018.

### Variável-alvo

A variável `ocorreu_sinistro` representa:

- **1:** pelo menos um sinistro registrado pela PRF naquela combinação UF × BR durante o dia.
- **0:** nenhum sinistro registrado pela PRF naquela combinação durante o dia.

A ausência de registros não implica necessariamente a ausência real de sinistros.

## Metodologia

O pipeline experimental contempla as seguintes etapas:

```mermaid
flowchart TD
    A[Dados abertos da PRF] --> B[Consolidação dos arquivos anuais]
    B --> C[Validação e padronização]
    C --> D[Construção do painel diário]
    D --> E[Engenharia de atributos]
    E --> F[Divisão temporal]
    F --> G[Treinamento dos modelos]
    G --> H[Otimização dos limiares]
    H --> I[Avaliação preditiva]
    I --> J[Experimentos complementares]
    J --> K[Análise e discussão dos resultados]
```

### Engenharia de atributos

A configuração completa utiliza 19 atributos, organizados em cinco grupos.

| Grupo | Quantidade | Atributos |
|---|---:|---|
| Identificação espacial | 2 | UF e BR |
| Calendário | 7 | Ano, mês, dia da semana, dia do ano, fim de semana, trimestre e feriado nacional |
| Contagem histórica | 3 | Quantidade de sinistros nos últimos 7, 14 e 30 dias |
| Frequência histórica | 3 | Quantidade de dias com sinistros nos últimos 7, 14 e 30 dias |
| Defasagens temporais | 4 | Ocorrência de sinistros em 1, 7, 14 e 30 dias anteriores |

Os atributos históricos são construídos por meio de janelas móveis e defasagens temporais, considerando exclusivamente registros anteriores ao dia previsto.

As variáveis categóricas são transformadas por One-Hot Encoding. Na Regressão Logística, os atributos numéricos também são padronizados.

### Divisão temporal

A separação dos dados respeita a ordem cronológica das observações.

| Conjunto | Período | Observações |
|---|---|---:|
| Inicialização histórica | 2017 | — |
| Treinamento | 2018–2023 | 503.930 |
| Validação | 2024 | 84.180 |
| Teste | 2025 | 83.950 |

Os modelos são ajustados no conjunto de treinamento. O conjunto de validação é utilizado para selecionar os limiares de classificação, enquanto o conjunto de teste é destinado à avaliação temporal posterior.

## Modelos preditivos

### Baseline histórico de 30 dias

Estima a probabilidade de ocorrência a partir da proporção de dias com registros de sinistros nos 30 dias anteriores.

O baseline constitui uma referência para avaliar os ganhos proporcionados pelos modelos de Machine Learning.

### Regressão Logística

Modelo de classificação probabilística utilizado como referência de aprendizado supervisionado, com regularização L2 e possibilidade de interpretação dos coeficientes estimados.

### XGBoost

Modelo baseado em Gradient Boosting de árvores de decisão, utilizado para investigar relações não lineares e interações entre os atributos preditivos.

Principais hiperparâmetros:

| Parâmetro | Valor |
|---|---:|
| `n_estimators` | 300 |
| `max_depth` | 4 |
| `learning_rate` | 0.05 |
| `subsample` | 0.8 |
| `colsample_bytree` | 0.8 |
| `objective` | binary:logistic |
| `tree_method` | hist |
| `random_state` | 42 |

### Seleção dos limiares

Os limiares dos três modelos são selecionados mediante maximização do F2-Score no conjunto de validação de 2024.

A busca utiliza 46 valores candidatos, entre 0,05 e 0,50, com incrementos de 0,01.

| Modelo | Limiar selecionado |
|---|---:|
| Baseline histórico | 0,14 |
| Regressão Logística | 0,15 |
| XGBoost | 0,17 |

O F2-Score atribui maior peso à revocação, priorizando a identificação de dias com registros de sinistros.

## Resultados

### Desempenho na validação — 2024

| Métrica | Baseline | Regressão Logística | XGBoost |
|---|---:|---:|---:|
| Average Precision | 0,8176 | 0,8308 | **0,8330** |
| ROC-AUC | 0,8810 | 0,8835 | **0,8852** |
| Precisão | 0,5403 | 0,5465 | **0,5505** |
| Revocação | **0,9279** | 0,9253 | 0,9233 |
| F1-Score | 0,6830 | 0,6872 | **0,6898** |
| F2-Score | 0,8115 | 0,8126 | **0,8132** |
| Brier Score | 0,1291 | 0,1280 | **0,1270** |
| Log Loss | 0,5072 | 0,3993 | **0,3954** |

### Desempenho no teste — 2025

| Métrica | Baseline | Regressão Logística | XGBoost |
|---|---:|---:|---:|
| Average Precision | 0,8121 | 0,8261 | **0,8285** |
| ROC-AUC | 0,8789 | 0,8812 | **0,8833** |
| Precisão | 0,5262 | 0,5359 | **0,5397** |
| Revocação | **0,9261** | 0,9260 | 0,9225 |
| F1-Score | 0,6711 | 0,6789 | **0,6810** |
| F2-Score | 0,8039 | **0,8083** | 0,8079 |
| Brier Score | 0,1292 | 0,1281 | **0,1270** |
| Log Loss | 0,4992 | 0,4000 | **0,3953** |

Valores em negrito representam o melhor resultado observado para cada métrica entre os três modelos originais.

Para Brier Score e Log Loss, valores menores representam melhor desempenho.

A métrica Average Precision (AP) é calculada por meio da função `average_precision_score`, não correspondendo necessariamente à integração trapezoidal da curva Precision-Recall.

### Matrizes de confusão — 2025

| Modelo | VP | FP | FN | VN |
|---|---:|---:|---:|---:|
| Baseline histórico | 27.091 | 24.391 | 2.161 | 30.307 |
| Regressão Logística | 27.087 | 23.461 | 2.165 | 31.237 |
| XGBoost | 26.985 | 23.011 | 2.267 | 31.687 |

### Desempenho por frequência histórica

As combinações UF × BR são estratificadas de acordo com a proporção de dias com registros de sinistros no período de treinamento.

| Faixa histórica | Combinações | Observações no teste |
|---|---:|---:|
| Muito baixa (0–10%) | 69 | 25.185 |
| Baixa (>10–30%) | 65 | 23.725 |
| Moderada (>30–70%) | 53 | 19.345 |
| Alta (>70–100%) | 43 | 15.695 |

A estratificação permite investigar diferenças de desempenho que não são evidenciadas pelas métricas globais.

## Experimentos complementares

O notebook inclui dez análises complementares destinadas ao aprofundamento dos resultados e à avaliação da consistência metodológica.

| Seção | Experimento | Objetivo |
|---|---|---|
| 10.1 | Verificação dos limiares | Confirmar a seleção simétrica dos limiares dos modelos |
| 10.2 | Desempenho por frequência histórica | Investigar diferenças entre perfis de rodovias |
| 10.3 | Análise de ablação | Avaliar a contribuição dos atributos de calendário |
| 10.4 | Discriminação temporal intrarrodovia | Investigar a capacidade de distinguir dias positivos dentro de cada rodovia |
| 10.5 | Consolidação das métricas | Sistematizar e reproduzir os resultados preditivos |
| 10.6 | Calibração probabilística | Avaliar a qualidade das probabilidades estimadas |
| 10.7 | Universo de rodovias | Investigar cobertura e critérios de elegibilidade |
| 10.8 | Correlação e multicolinearidade | Identificar associações e redundâncias entre atributos |
| 10.9 | Interpretabilidade | Avaliar coeficientes, Total Gain e Permutation Feature Importance |
| 10.10 | Redução de atributos | Investigar o desempenho de uma configuração mais parcimoniosa |

### Discriminação temporal intrarrodovia

A avaliação intrarrodovia evidencia diferenças importantes entre o desempenho agregado e a capacidade de antecipar variações temporais dentro de uma mesma combinação UF × BR.

| Modelo | ROC-AUC global | ROC-AUC macro intrarrodovia |
|---|---:|---:|
| Frequência histórica fixa | 0,8832 | 0,5000 |
| Baseline de 30 dias | 0,8789 | 0,4871 |
| Regressão Logística | 0,8812 | 0,5259 |
| XGBoost | 0,8833 | 0,5225 |

As métricas globais consideram as 230 combinações, enquanto as métricas macro intrarrodovia consideram as 214 combinações que apresentam ambas as classes no teste de 2025.

Os resultados indicam que parte relevante do desempenho global está associada à heterogeneidade histórica entre rodovias.

### Calibração probabilística

A avaliação da calibração contempla Brier Score, Brier Skill Score, Log Loss, Expected Calibration Error (ECE), Maximum Calibration Error (MCE) e curvas de calibração.

| Modelo | Brier Score | ECE | Log Loss |
|---|---:|---:|---:|
| Baseline histórico | 0,1292 | 0,0132 | 0,4992 |
| Regressão Logística | 0,1281 | 0,0121 | 0,4000 |
| XGBoost | **0,1270** | **0,0041** | **0,3953** |

Resultados referentes ao teste de 2025.

### Interpretabilidade

A interpretação dos modelos utiliza diferentes abordagens:

- Coeficientes padronizados e Odds Ratio para a Regressão Logística.
- Gain e Total Gain para o XGBoost.
- Permutation Feature Importance (PFI) individual e agrupada para ambos os modelos.
- Correlações de Pearson e Spearman.
- Variance Inflation Factor (VIF).

Os resultados destacam a relevância dos atributos históricos, especialmente aqueles construídos a partir da janela de 30 dias.

No XGBoost, a contagem de sinistros nos últimos 30 dias representa aproximadamente 86,77% do Total Gain.

As medidas de importância são interpretadas como indicadores de contribuição preditiva, não como evidências de causalidade.

### Redução de atributos

Com base nas análises de correlação, multicolinearidade e importância preditiva, foi avaliada uma configuração reduzida de oito atributos.

| Atributo mantido |
|---|
| `uf` |
| `br` |
| `ano` |
| `dia_semana` |
| `dia_ano` |
| `sinistros_ultimos_14d` |
| `sinistros_ultimos_30d` |
| `dias_com_sinistro_ultimos_30d` |

A configuração representa uma redução de 57,89% na quantidade de atributos originais.

| Modelo | Configuração | AP | F2-Score | Brier Score |
|---|---|---:|---:|---:|
| Regressão Logística | Completa | 0,8261 | 0,8083 | 0,1281 |
| Regressão Logística | Reduzida | 0,8259 | 0,8076 | 0,1282 |
| XGBoost | Completa | 0,8285 | 0,8079 | 0,1270 |
| XGBoost | Reduzida | 0,8285 | 0,8087 | 0,1270 |

Resultados referentes ao teste de 2025.

A configuração reduzida do XGBoost apresentou desempenho global próximo ao da configuração completa. Entretanto, essa proximidade não constitui demonstração de equivalência estatística.

Os modelos completos permanecem como referências principais do estudo.

## Principais conclusões

- O XGBoost apresentou a maior Average Precision entre os modelos originais.
- A Regressão Logística apresentou o maior F2-Score entre os modelos originais no teste de 2025.
- O baseline histórico apresentou desempenho competitivo, evidenciando a relevância do histórico recente de sinistros.
- Os ganhos globais dos modelos de Machine Learning foram incrementais.
- A discriminação temporal intrarrodovia permaneceu limitada.
- O XGBoost apresentou os melhores indicadores globais de calibração probabilística.
- Os atributos históricos de 30 dias concentraram parte relevante da importância preditiva.
- A redução de atributos demonstrou potencial de simplificação dos modelos, especialmente do XGBoost.

## Limitações e considerações éticas

A interpretação dos resultados deve considerar as seguintes limitações:

- A granularidade UF × BR não permite identificar pontos críticos específicos ao longo das rodovias.
- A ausência de informações sobre exposição ao tráfego impede a estimação direta do risco por veículo ou quilômetro percorrido.
- A ausência de registros na PRF não comprova a ausência real de sinistros.
- Os dados estão sujeitos à cobertura institucional, à subnotificação e a possíveis vieses de registro e fiscalização.
- A definição do universo de rodovias a partir de 2017 restringe a generalização para combinações não contempladas.
- O desempenho global pode refletir diferenças históricas entre rodovias, sem representar capacidade equivalente de antecipação temporal.
- Os experimentos complementares possuem caráter exploratório, considerando a inspeção prévia dos resultados de 2025.
- As probabilidades estimadas não devem ser utilizadas isoladamente para decisões operacionais de fiscalização ou alocação de recursos públicos.

## Estrutura do repositório

```text
Roadcast/
├── data/
│   └── .gitkeep
├── notebooks/
│   └── roadcast_pipeline.ipynb
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

O notebook principal contém todas as etapas de processamento, modelagem, avaliação e análise dos resultados.

Os arquivos de dados originais e consolidados não são versionados no repositório.

## Reprodutibilidade

Esta seção descreve os procedimentos necessários para reproduzir os experimentos, desde a obtenção dos dados até a avaliação dos modelos.

### 1. Pré-requisitos

- Python 3.11.2 (versão utilizada na validação experimental)
- Git
- Jupyter Notebook ou Visual Studio Code com a extensão Jupyter

Recomenda-se a utilização de um ambiente virtual exclusivo para o projeto, evitando conflitos com dependências instaladas em outros ambientes Python.

### 2. Clonar o repositório

```bash
git clone https://github.com/gabrielbpontes/Roadcast.git
cd Roadcast
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativação no Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Ativação no Linux ou macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` especifica as versões das dependências diretas utilizadas durante o desenvolvimento e a validação experimental do projeto.

| Biblioteca | Versão |
|---|---|
| Pandas | 2.2.3 |
| NumPy | 1.26.4 |
| Scikit-learn | 1.6.1 |
| XGBoost | 3.0.5 |
| Holidays | 0.108 |
| Matplotlib | 3.10.0 |
| IPykernel | 6.25.0 |

Após a instalação, verifique a consistência das dependências:

```bash
python -m pip check
```

A saída esperada é:

```text
No broken requirements found.
```

A utilização de um ambiente virtual isolado e de versões fixas das dependências diretas contribui para a reprodutibilidade dos experimentos.

### 5. Obter os dados

Acesse o portal de [Dados Abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf).

Localize os arquivos de sinistros de trânsito agrupados por ocorrência e realize o download dos arquivos anuais referentes ao período de 2017 a 2025.

Extraia os arquivos compactados e disponibilize os CSVs diretamente na pasta `data/`, respeitando a seguinte nomenclatura:

```text
data/
├── datatran2017.csv
├── datatran2018.csv
├── datatran2019.csv
├── datatran2020.csv
├── datatran2021.csv
├── datatran2022.csv
├── datatran2023.csv
├── datatran2024.csv
└── datatran2025.csv
```

Os arquivos devem preservar a estrutura original disponibilizada pela PRF. O pipeline utiliza o separador `;` e a codificação `cp1252` na leitura dos arquivos anuais.

### 6. Executar o notebook

Abra o arquivo:

```text
notebooks/roadcast_pipeline.ipynb
```

No Visual Studio Code ou Jupyter Notebook:

1. Selecione o interpretador Python do ambiente virtual criado anteriormente.
2. Reinicie o kernel.
3. Execute todas as células sequencialmente utilizando a opção **Run All**.

A consolidação inicial gera automaticamente o arquivo:

```text
data/acidentes_prf_2017_2025.csv
```

Não é necessário realizar a consolidação manualmente.

### 7. Etapas da execução

| Seção | Procedimento |
|---|---|
| 1 | Consolidação dos arquivos anuais |
| 2 | Validação da integridade dos dados |
| 3 | Padronização e tratamento dos registros |
| 4 | Definição das unidades espaciais e construção do painel diário |
| 5 | Engenharia de atributos |
| 6 | Preparação dos conjuntos de modelagem |
| 7 | Treinamento e validação dos modelos |
| 8 | Avaliação no conjunto de teste |
| 9 | Avaliação de limiares adaptativos |
| 10 | Experimentos complementares |
| 11 | Considerações finais |

### 8. Verificar os resultados

Ao final da execução, o notebook apresenta:

- Estatísticas descritivas e verificações da base de dados.
- Métricas de validação e teste.
- Limiares de classificação.
- Matrizes de confusão.
- Resultados estratificados por frequência histórica.
- Curvas de calibração.
- Análises de correlação e multicolinearidade.
- Importância dos atributos.
- Comparação entre configurações completas e reduzidas.
- Verificações computacionais de consistência.

A semente aleatória 42 é utilizada nos procedimentos estocásticos pertinentes.

Os experimentos foram executados e validados utilizando Python 3.11.2 em ambiente Windows, com as versões das dependências diretas especificadas no arquivo `requirements.txt`.

A reprodução dos resultados depende da utilização das mesmas versões dos dados e de um ambiente computacional compatível. Diferenças nas dependências transitivas, no sistema operacional e nas atualizações retrospectivas dos arquivos disponibilizados pela PRF podem produzir variações nos resultados.

## Tecnologias

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento do pipeline |
| Pandas | Manipulação e tratamento dos dados |
| NumPy | Operações numéricas |
| Scikit-learn | Pré-processamento, modelagem e avaliação |
| XGBoost | Classificação supervisionada |
| Holidays | Identificação de feriados nacionais |
| Matplotlib | Visualização dos resultados |
| Jupyter Notebook | Desenvolvimento e documentação experimental |
| Git e GitHub | Controle de versão e disponibilização do código |

## Contexto acadêmico

**Instituição:** Universidade Federal da Paraíba (UFPB)

**Centro:** Centro de Ciências Sociais Aplicadas (CCSA)

**Curso:** Ciência de Dados para Negócios

**Modalidade:** Trabalho de Conclusão de Curso — Relato Monográfico

**Título:** Previsão de Ocorrência de Sinistros em Rodovias Federais Brasileiras com Técnicas de Machine Learning

**Autor:** Gabriel Pontes

**Orientador:** Prof. Dr. Hilton Martins de Brito Ramalho

**Ano:** 2026

## Licença

As informações sobre a licença do código estão disponíveis no arquivo [LICENSE](LICENSE).

Os dados utilizados são disponibilizados publicamente pela Polícia Rodoviária Federal e estão sujeitos às condições estabelecidas pela fonte original.
