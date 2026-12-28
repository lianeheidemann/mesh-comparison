# ADR-0001 — Orientação inicial do ICP

**Status:** aceita em 28/12/2026, com aprovação da usuária.
**Contratos afetados:** CC-04 (gatilho e transformação ICP). Não altera CC-05 a CC-13 nem as unidades das saídas.

## Contexto

No par `2-yoshi`, o `mod-yoshi.stl` está girado 90° no eixo Z em relação à GT. O ICP começava só com centro e escala das caixas, sem rotação. Ele se perdia e encolhia a RM para escala 0,0034: a RM aparecia como um ponto na pré-visualização, e as métricas pós-alinhamento não representavam a reconstrução.

## Alternativas consideradas

1. **Girar o arquivo do Yoshi.** Corrige só esse par e aumenta o repositório em cerca de 99 MB. Não resolve outros pares.
2. **Testar orientações antes do ICP (escolhida).** Compara 24 rotações de quarto de volta, cada uma com o ajuste por caixas, e usa a de menor MSE simétrico.

## Decisão

Antes do ICP, `common/alignment.py::initial_similarity` testa as 24 rotações que levam eixos em eixos (a identidade primeiro). Para cada uma, monta a partida com `initial_similarity_from_bboxes` e mede o `symmetric_mse`. A identidade só é trocada se outra rotação reduzir o MSE em mais de `1e-9 × diagonal²` do alvo. A mesma função é usada pela pré-visualização (`gui/outputs.py::fit_for_preview`), sobre 5.000 pontos amostrados.

Não mudam: limiar (`1e-4`), amostragem (50.000 pontos, seeds 1 e 2), distâncias, iterações, duas etapas de ICP e escala uniforme. A transformação escolhida continua em `final_transform`.

## Resultados

Mesmos parâmetros da interface (`-135°`, `25,264°`, `1600 × 1200`), execução geométrica.

| Par | Medida | Antes | Depois |
| --- | --- | --- | --- |
| `2-yoshi` | Orientação inicial | identidade | rotação 9 de 24 |
| | Escala da transformação | 0,0034 | 0,1116 |
| | MSE simétrico pós-alinhamento (normalizado) | 0,03577 | 0,000137 |
| | Chamfer médio (unidades da GT) | 0,01850 | 0,00134 |
| | Hausdorff simétrico (unidades da GT) | 0,07178 | 0,00839 |
| | RMSE simétrico (unidades da GT) | 0,02789 | 0,00173 |
| | Fitness do ICP | — | 0,99538 |
| `1-monkey` | Todas as colunas de `metrics_geometry.csv` | igual ao registro de `code/examples/output/` (diferença máxima 0,0) | igual |

O `1-monkey` não aciona o ICP (MSE pré-alinhamento 7,3 × 10⁻⁵ < 1 × 10⁻⁴), então a mudança não o afeta. O "antes" do `2-yoshi` é o CSV da execução feita pela usuária na interface.

## Consequências

- Os CSVs de pares que acionam o ICP podem mudar. Resultados antigos desses pares devem ser refeitos antes de comparação; o `1-monkey` não muda.
- A escolha é uma busca discreta: só cobre giros de 90°. Pares com orientação diferente desses giros ainda dependem do ICP local.
- Em objetos quase simétricos, duas orientações podem ter MSE equivalente. A tolerância evita trocar a identidade por ruído numérico, mas a escolha entre orientações simétricas não é garantida.
- O ICP continua sem garantia de mínimo global (CC-04).

## Validação

- `tests/test_common.py`: as 24 rotações são próprias e a identidade vem primeiro; a identidade é mantida para formas que já coincidem; uma nuvem assimétrica girada 90° e escalada é recuperada; o ICP alinha a mesma nuvem com escala 2 e erro abaixo de `1e-6`.
- `tests/test_outputs.py`: a pré-visualização desfaz um giro de 90° combinado com escala e translação.
- Execução completa do `2-yoshi` e do `1-monkey` com a nova versão (tabela acima).

## Reavaliar quando

- Houver pares com orientações fora dos giros de 90° que não convergem.
- Surgirem casos de simetria em que a escolha entre orientações altere a métrica reportada.
