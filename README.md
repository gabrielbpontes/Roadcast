# Roadcast

**Previsão de Ocorrência de Sinistros em Rodovias Federais Brasileiras: Potencial e Limites do Machine Learning**

Trabalho de Conclusão de Curso — Bacharelado em Ciência de Dados para Negócios, UFPB. Modalidade: Relato Monográfico. Orientador: Prof. Dr. Hilton Martins de Brito Ramalho.

## Problema e contribuição

Classificação binária diária por UF × BR: estimar a ocorrência de pelo menos um sinistro registrado pela PRF. O Roadcast é um artefato experimental de pesquisa, não um sistema operacional implantado.

A elevada discriminação global não implica capacidade equivalente de antecipar variações temporais dentro de uma rodovia. A frequência histórica fixa reproduz quase toda a habilidade discriminatória global do XGBoost acima do acaso; os modelos supervisionados apresentam ROC-AUC macro intrarrodovia próxima de 0,5.

## Dados e protocolo

Fonte: [Dados Abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf), arquivos agrupados por ocorrência, 2017–2025.

| Indicador | Valor |
|---|---:|
| Registros originais | 632.713 |
| Unidades UF × BR | 230 |
| Painel 2018–2025 | 672.060 |
| Treino 2018–2023 | 503.930 |
| Validação 2024 | 84.180 |
| Teste 2025 | 83.950 |
| Atributos completos / reduzidos | 19 / 8 |

2017 define o universo elegível e inicializa o histórico. Os atributos incluem identificação espacial, calendário, contagens e frequências móveis de 7, 14 e 30 dias e defasagens de 1, 7, 14 e 30 dias. As janelas excluem o dia previsto. A avaliação é cronológica; os limiares são selecionados na validação. As análises complementares são exploratórias após inspeção do teste.

## Referências e modelos

- F: frequência fixa estimada no treino.
- H: frequência dos 30 dias anteriores.
- L: Laplace, (dias positivos + 1)/32.
- S: suavização inspirada em Bayes Empírico, (dias positivos + 60 × F)/90; k selecionado na validação.
- RL: regressão logística; XGB: XGBoost.

### Resultados registrados no teste de 2025

| Modelo | ROC-AUC global | ROC-AUC macro intrarrodovia | Brier score |
|---|---:|---:|---:|
| F | 0,8832 | 0,5000 | 0,127602 |
| H | 0,8789 | 0,4871 | 0,129231 |
| S | 0,8846 | 0,4871 | 0,126654 |
| RL | 0,8812 | 0,5259 | 0,128108 |
| XGB | 0,8833 | 0,5225 | 0,126999 |

AP de F: 0,8250; AP do XGB: 0,8285. Macro ROC considera unidades com ambas as classes. Brier menor é melhor. As razões de habilidade acima do acaso não são decomposições de variância nem estimativas causais. Consulte as saídas completas no notebook e em `resultados/`.

## Experimentos complementares

Seções 10.1–10.10: limiares, estratos, ablação, discriminação intrarrodovia, consolidação de métricas, calibração, universo elegível, redundância, interpretabilidade e redução de atributos.

Seções 11.1–11.9:
1. Frequência histórica fixa.
2. Ablação do calendário intrarrodovia.
3. Importância por permutação intrarrodovia.
4. Parcimônia intrarrodovia.
5. Bootstrap pareado por unidade rodoviária.
6. Suavização inspirada em Bayes Empírico.
7. Laplace e Brier Skill Score relativo a F.
8. Saturação do alvo e autocorrelação temporal.
9. Volume de alertas e implicações operacionais.

## Estrutura

```text
Roadcast/
├── data/                     # CSVs locais, não versionados
├── notebooks/roadcast_pipeline.ipynb
├── resultados/
│   ├── tabelas/              # CSVs e texto das saídas persistidas
│   ├── figuras_notebook/
│   ├── figuras_monografia/
│   └── manifesto.csv
├── scripts/checksums.py
├── docs/REPRODUTIBILIDADE.md
├── MODEL_CARD.md
├── CHECKSUMS.txt              # hashes de referência dos nove CSVs
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Reprodução

Python 3.11.2 (metadados do notebook). Na raiz do projeto:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Baixe os nove CSVs agrupados por ocorrência e coloque em `data/datatran2017.csv` até `data/datatran2025.csv`. O notebook espera separador `;` e codificação cp1252. A primeira etapa gera `data/acidentes_prf_2017_2025.csv`.

```bash
python scripts/checksums.py verificar
```

Abra o notebook em um editor Jupyter com o kernel do ambiente virtual, reinicie o kernel e execute todas as células em ordem. Para execução automatizada, consulte [o protocolo de reprodução](docs/REPRODUTIBILIDADE.md).

**Estado:** execução integral em ambiente virtual isolado (Windows, Python 3.11.2) concluída em 04/12/2026, com equivalência das métricas exibidas e das 30 figuras RGB. Consulte o [relatório de reprodutibilidade](docs/RELATORIO_REPRODUTIBILIDADE.md). Os resultados exportados continuam sendo snapshots da execução original. Reprodução independente e multiplataforma não realizadas.

## Limitações e uso responsável

O alvo é registro de sinistro, não risco por veículo ou quilômetro. A granularidade UF × BR não localiza pontos críticos. Ausência de registro não prova ausência de ocorrência; há possíveis vieses de cobertura e fiscalização. O universo fixado em 2017 limita extrapolação. Não utilizar isoladamente para alocação de recursos, fiscalização ou decisões de segurança viária. A importância preditiva não implica causalidade.

Consulte [MODEL_CARD.md](MODEL_CARD.md) para detalhes e `LICENSE` para a licença do código. Os dados são provenientes da PRF e sujeitos às condições da fonte.
