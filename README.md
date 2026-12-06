# Roadcast

**Previsão de Ocorrência de Sinistros em Rodovias Federais Brasileiras: Potencial e Limites do *Machine Learning***

Trabalho de Conclusão de Curso — Bacharelado em Ciência de Dados para Negócios, UFPB. Modalidade: Relato Monográfico. Orientador: Prof. Dr. Hilton Martins de Brito Ramalho.

## Problema e contribuição

Classificação binária diária por UF × BR: estimar a ocorrência de pelo menos um sinistro registrado pela PRF. O Roadcast é um artefato experimental de pesquisa, não um sistema operacional implantado.

A elevada discriminação global não implica capacidade equivalente de antecipar variações temporais dentro de uma rodovia. A frequência histórica fixa reproduz quase toda a habilidade discriminatória global do XGBoost acima da prevalência em AP. A referência suavizada S apresenta a melhor ROC-AUC global e as menores perdas probabilísticas no teste; os intervalos básicos não sustentam superioridade consistente dos modelos supervisionados frente a F ou S. A referência semanal W, complementar e retrospectiva, supera RL e XGB em ROC-AUC macro intrarrodovia, sem dominar todas as métricas. O sinal temporal identificado permanece limitado.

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
- W: frequência por UF × BR e dia da semana, estimada no treino (análise pós-hoc).
- RL: regressão logística; XGB: XGBoost.

### Resultados registrados no teste de 2025

| Modelo | ROC-AUC global | ROC-AUC macro intrarrodovia | Brier score |
|---|---:|---:|---:|
| F | 0,8832 | 0,5000 | 0,127602 |
| H | 0,8789 | 0,4871 | 0,129231 |
| S | 0,8846 | 0,4871 | 0,126654 |
| W (pós-hoc) | 0,8841 | 0,5466 | 0,127166 |
| RL | 0,8812 | 0,5259 | 0,128108 |
| XGB | 0,8833 | 0,5225 | 0,126999 |

AP de F: 0,8250; AP do XGB: 0,8285. Macro ROC considera unidades com ambas as classes. Brier menor é melhor. As razões de habilidade acima do acaso não são decomposições de variância nem estimativas causais. Consulte as saídas completas no notebook e em `resultados/`.

## Experimentos complementares

O notebook inclui avaliações de limiares, estratos, ablação, discriminação intrarrodovia, calibração, redundância, interpretabilidade, parcimônia, bootstrap pareado, suavização, saturação, autocorrelação e alertas retrospectivos. Os intervalos básicos constituem a análise principal; os percentílicos e BCa são análises de sensibilidade.

## Estrutura

- `data/`: nove CSVs anuais da PRF, obtidos separadamente.
- `notebooks/roadcast_pipeline.ipynb`: fluxo científico.
- `resultados/`: tabelas e figuras de referência.
- `docs/`: protocolo de reprodução e model card.
- `requirements.txt`: dependências.
- `CHECKSUMS.txt`: registro estático de integridade dos nove CSVs.

## Reprodução

Use Python 3.11.2. Na raiz do projeto, crie um ambiente virtual e instale:

```bash
python -m pip install -r requirements.txt
```

Coloque os nove arquivos `datatran2017.csv` a `datatran2025.csv` em `data/` (separador `;`, cp1252). A primeira célula consolida os dados. Abra o notebook em Jupyter ou VS Code/Cursor, selecione o kernel e execute Run All. A última seção exporta os resultados finais. Consulte `docs/REPRODUTIBILIDADE.md`.

A revisão científica de base é `afbf700d9a7f7e01c1f3581bc243e68ae3617f00`; a identificação de distribuição da V07 para a banca é `v1.1-banca`. A tag anterior, `v1.0-defesa`, preserva a revisão que foi reexecutada em ambiente isolado em 04/12/2026. Para a revisão refatorada, o autor informou a execução completa em kernel limpo, com 120 células de código executadas e sem saídas de erro no notebook salvo. Não se trata de reprodução independente. Em 06/12/2026, os nove hashes locais coincidiram com o registro histórico. A data original de download não foi recuperada.

## Limitações e uso responsável

O alvo é registro de sinistro, não risco por veículo ou quilômetro. A granularidade UF × BR não localiza pontos críticos. Ausência de registro não prova ausência de ocorrência; há possíveis vieses de cobertura e fiscalização. O universo fixado em 2017 limita extrapolação. Não utilizar isoladamente para alocação de recursos, fiscalização ou decisões de segurança viária. A importância preditiva não implica causalidade.

Consulte [MODEL_CARD.md](docs/MODEL_CARD.md) para detalhes e `LICENSE` para a licença do código. Os dados são provenientes da PRF e sujeitos às condições da fonte.
