# Reprodução do Roadcast

1. Use Python 3.11.2 e instale `requirements.txt` em ambiente virtual.
2. Obtenha os nove CSVs por ocorrência da PRF (2017–2025), conforme o README, e coloque-os em `data/`. O registro estático `CHECKSUMS.txt` permite conferir a identidade dos arquivos de entrada. Registre a data de novas extrações; a data original de download desta pesquisa não foi recuperada.
3. Abra `notebooks/roadcast_pipeline.ipynb` e execute todas as células em kernel limpo.
4. Confira 632.713 registros, 230 unidades, painel de 672.060 observações e partições 503.930/84.180/83.950.
5. Compare métricas, intervalos e figuras com a monografia e os resultados de referência. Diferenças numéricas pequenas podem decorrer do ambiente; igualdade binária não é requisito científico.

## Identificação e evidência de execução

- Revisão científica de base: `afbf700d9a7f7e01c1f3581bc243e68ae3617f00`.
- Identificação de distribuição da V07 para a banca: `v1.1-banca`.
- A tag `v1.0-defesa` preserva o estado anterior (`3951fb624e08cca304956ac4db8fa077f9e4a501`), reexecutado em ambiente isolado em 04/12/2026. A reexecução anterior não valida automaticamente a refatoração.
- O autor informou a execução integral da versão refatorada por Restart Kernel and Run All, com 120 células de código executadas e sem saídas de erro no notebook salvo. Isso não constitui reprodução independente em novo ambiente.
- Em 06/12/2026, a saída de `Get-FileHash data/datatran*.csv -Algorithm SHA256 | Format-List` no PowerShell apresentou 9/9 correspondências com o registro histórico. A data de acesso bibliográfico ao portal (11/08/2026) não é a data de download.
- Nenhum experimento novo foi executado durante a consolidação documental da V07.

Os dados da PRF podem ser atualizados retroativamente. Caso um novo download apresente hash diferente, não o trate como a mesma extração sem investigação.
