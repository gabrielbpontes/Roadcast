# Relatório de reprodutibilidade — Roadcast

Data: 04/12/2026. Referência Git: `9bc3bc0`. Execução local informada pelo autor: Windows, Python 3.11.2, ambiente `.env-repro`, kernel `roadcast-repro`, nbconvert, 585,432 s, código de saída 0. Nove hashes de entrada e hash do notebook original conferidos antes e depois pelo autor. Aviso não fatal de Proactor/ZeroMQ. As versões transitivas são registradas no arquivo local `requirements-repro.txt`.

## Comparação programática

Original: SHA-256 `e3c4887b9d4031d4d238df283e5b5bcdf97b2067f145aaf77d0cb4f74cc7b12c` (ZIP fase A). Reproduzido: SHA-256 `4d512083154b01babf06acef1d5f1d164db5f4c382d7fca9edb0e8dfba3ca919`.

Ambos: 218 células, 89 células de código executadas, zero saídas de erro; fontes de todas as células idênticas. As 30 imagens PNG incorporadas coincidem em dimensões e pixels RGB. A identidade binária não é exigida.

Diferenças textuais (índices iniciados em zero): 2, caminho; 24, 27, 47, 50, 121, ordenação de empates; 111, seleção/ordenação de exemplos empatados; 165, 168, 169, 184, 192, tempos; 203, ordenação de limiares empatados e candidato secundário 0,22 versus 0,23, com métricas exibidas iguais e limiar selecionado 0,16 preservado.

## Confronto direto com a monografia

Arquivo: `Roadcast_v06_revisada.pdf`. Conferência automatizada por posição de modelo e métrica, com arredondamento a quatro casas: tabelas 12 e 13 (48 valores cada) e tabela 18 (20 valores), total 116 campos coincidentes. Não constitui nova auditoria integral das 30 tabelas nem das figuras derivadas do PDF.

- Tabela 12 | AP | 6 valores coincidentes
- Tabela 12 | ROC-AUC | 6 valores coincidentes
- Tabela 12 | Precisão | 6 valores coincidentes
- Tabela 12 | Revocação | 6 valores coincidentes
- Tabela 12 | F1 | 6 valores coincidentes
- Tabela 12 | F2 | 6 valores coincidentes
- Tabela 12 | Brier | 6 valores coincidentes
- Tabela 12 | Log loss | 6 valores coincidentes
- Tabela 13 | AP | 6 valores coincidentes
- Tabela 13 | ROC-AUC | 6 valores coincidentes
- Tabela 13 | Precisão | 6 valores coincidentes
- Tabela 13 | Revocação | 6 valores coincidentes
- Tabela 13 | F1 | 6 valores coincidentes
- Tabela 13 | F2 | 6 valores coincidentes
- Tabela 13 | Brier | 6 valores coincidentes
- Tabela 13 | Log loss | 6 valores coincidentes
- Tabela 18 | 20 valores coincidentes

## Limites e conclusão

O teste demonstra execução integral e equivalência dos resultados exibidos no ambiente testado. Não é reprodução independente, não testa outras plataformas, não compara valores intermediários não persistidos e não comprova a proveniência independente dos CSVs. Não houve alteração do notebook científico. A conferência direta da monografia nesta fase é parcial.
