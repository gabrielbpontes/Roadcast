# Protocolo de reprodução — fase B

Estado: execução integral concluída em ambiente virtual isolado em 04/12/2026. Consulte RELATORIO_REPRODUTIBILIDADE.md.

1. Obter os nove arquivos originais da PRF conforme README; registrar URL, data de obtenção e versão, se disponível. Não substituir arquivos silenciosamente.
2. Verificar hashes com `python scripts/checksums.py verificar`. Não regenerar o manifesto de referência para validar uma reprodução.
3. Criar ambiente Python 3.11.2 e instalar requirements. Registrar `python --version`, `python -m pip freeze` e sistema operacional. As dependências diretas estão fixadas, mas as transitivas ainda não constituem lockfile.
4. Executar o notebook do início ao fim em kernel novo. Alternativa automatizada: instalar `nbconvert` no ambiente de teste, registrar sua versão e executar `python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 --output roadcast_reproduzido.ipynb notebooks/roadcast_pipeline.ipynb`. Não sobrescrever o notebook de referência.
5. Conferir contagens anuais (89.567; 69.333; 67.558; 63.585; 64.567; 64.606; 67.766; 73.202; 72.529), total 632.713, painel 672.060, 230 unidades e partições 503.930/84.180/83.950.
6. Comparar métricas, matrizes, bootstrap, calibração e alertas com as saídas persistidas e a monografia. Registrar diferenças e tolerâncias justificadas; não presumir igualdade bit a bit entre plataformas.
7. Registrar falhas, correções, ambiente e evidências. Só após validação criar a tag v1.0-defesa.

Os resultados exportados na fase A são snapshots das saídas existentes, não resultados reproduzidos. Índices do manifesto começam em zero. CSVs extraídos de HTML podem conter o índice exibido; saídas textuais preservam o formato original. Figuras da monografia são cópias dos arquivos gráficos do ZIP LaTeX v06 revisado; diagramas TikZ não são arquivos gráficos separados.
