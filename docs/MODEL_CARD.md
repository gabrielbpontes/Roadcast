# Model card — Roadcast

## Identificação
Artefato de pesquisa acadêmica (UFPB), associado à monografia Roadcast. Modelos: regressão logística e XGBoost; referências F, H, L, S e W (pós-hoc). Não há modelo serializado ou serviço de inferência disponibilizado.

## Uso pretendido e não pretendido
Avaliação científica da previsibilidade diária de registros de sinistros por UF × BR. Não se destina a prever acidentes individuais, localizar quilômetros críticos, estimar risco por exposição ao tráfego ou automatizar fiscalização.

## Dados e avaliação
PRF, 2017–2025; 230 unidades; painel de 672.060 observações. Treino 2018–2023, validação 2024, teste 2025. Alvo binário: pelo menos um registro no dia. Atributos espaciais, calendário e histórico anterior ao dia-alvo. Configurações de 19 e 8 atributos. Consulte o notebook para hiperparâmetros e implementação exata.

Métricas: AP, ROC-AUC global e macro intrarrodovia, precisão, revocação, F1/F2, Brier, BSS, perda logarítmica, ECE e MCE. Bootstrap pareado por unidade rodoviária com 1.000 réplicas globais e 10.000 intrarrodovia. Limiar selecionado na validação; experimentos adicionais exploratórios após inspeção do teste. Intervalos básicos como análise principal; percentílicos e BCa como sensibilidade.

## Resultados registrados
F: ROC global 0,8832, macro 0,5000; RL: 0,8812 e 0,5259; XGB: 0,8833 e 0,5225. S: ROC global 0,8846 e Brier 0,126654. W (pós-hoc): ROC global 0,8841 e macro 0,5466. S iguala ou supera os modelos em diversas métricas globais; a superioridade consistente dos modelos frente a F ou S não é sustentada. W supera RL e XGB em ROC-AUC macro intrarrodovia, mas não em todas as métricas. Consulte `resultados/tabelas/` e as saídas do notebook.

## Riscos e limitações
Subnotificação, mudanças de cobertura, ausência de exposição ao tráfego, heterogeneidade espacial, saturação do alvo binário e dependência temporal. O universo de unidades é definido a partir de 2017. A avaliação não demonstra generalização para rodovias novas ou períodos futuros. Importâncias não são causais. Alertas são simulações retrospectivas, não intervenções avaliadas em campo.

## Estado de validação
A revisão científica de base é `afbf700d9a7f7e01c1f3581bc243e68ae3617f00`. A execução integral da versão refatorada em kernel limpo foi informada pelo autor; o notebook salvo apresenta 120 células de código executadas e nenhuma saída de erro. Não há reprodução independente dessa revisão, validação prospectiva ou teste de implantação concluídos. Em 06/12/2026, os nove CSVs locais coincidiram com os hashes históricos. A data original de download não foi recuperada. Não há alegação de equivalência estatística entre configurações completas e reduzidas. Consulte `docs/REPRODUTIBILIDADE.md`.
