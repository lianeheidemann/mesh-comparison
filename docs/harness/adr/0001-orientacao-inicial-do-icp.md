# ADR-0001 — Orientação inicial do ICP

**Status:** aceita em 28/12/2026, com aprovação da usuária.
**Contratos afetados:** CC-04 (gatilho e transformação ICP). Não altera CC-05 a CC-13 nem as unidades das saídas.

## Contexto

O ICP começava só com centro e escala das caixas, sem rotação. Quando a RM estava girada em relação à GT, ele se perdia e podia encolher a RM. No par `2-yoshi`, o `mod-yoshi.stl` está girado 90° no eixo Z e o ICP chegava à escala 0,0034: a RM aparecia como um ponto na pré-visualização e as métricas pós-alinhamento não representavam a reconstrução.

A posição de entrada não é garantida, então a busca precisa cobrir qualquer rotação, não só giros de 90°.

## Alternativas consideradas

1. **Girar o arquivo do Yoshi.** Corrige só esse par, aumenta o repositório em cerca de 99 MB e não resolve outros casos.
2. **Só os 24 giros de 90°.** Resolve o Yoshi, mas não as posições arbitrárias pedidas pela usuária.
3. **Busca de triagem e refinamento sobre rotações espalhadas (escolhida).**
4. **Registro global por características (FPFH + RANSAC).** Não foi usada: exige outra amostragem e outra fonte de aleatoriedade, o que muda mais o método.

## Decisão

Antes do ICP, `common/alignment.py::initial_similarity` faz uma busca em três passos:

1. **Triagem:** 624 candidatos, os 24 giros de quarto de volta mais 600 rotações espalhadas uniformemente em SO(3) pela sequência super-Fibonacci (determinística, sem sorteio). Cada candidato recebe o ajuste por caixas (`initial_similarity_from_bboxes`) e o MSE simétrico em 1.000 pontos por malha.
2. **Refinamento:** os 20 melhores e a identidade recebem um ICP curto com escala, em 3.000 pontos por malha, 30 iterações e limites 0,25 e 0,05. Vence o menor MSE simétrico refinado.
3. **Preservação:** se a identidade refinada ficar a até 1% do vencedor, a partida é a identidade do ajuste por caixas, a mesma de antes. Assim, pares já alinhados não mudam.

Não mudam: limiar `1e-4` (o ICP só roda acima dele), amostragem de 50.000 pontos com seeds 1 e 2, as duas etapas do ICP final, distâncias, escala uniforme e as colunas dos CSVs. A transformação escolhida fica em `final_transform`.

A pré-visualização (`gui/outputs.py::fit_for_preview`) usa a mesma busca sobre 5.000 pontos por malha.

## Resultados

Parâmetros da interface (`-135°`, `25,264°`, `1600 × 1200`), execução geométrica completa.

| Caso | Medida | Antes | Depois |
| --- | --- | --- | --- |
| `2-yoshi` (girado 90°) | Candidato escolhido | identidade | 41 de 624 |
| | Escala da transformação | 0,0034 | 0,1116 |
| | MSE simétrico pós-alinhamento (normalizado) | 0,03577 | 0,000137 |
| | Chamfer médio (unidades da GT) | 0,01850 | 0,00134 |
| | Hausdorff simétrico (unidades da GT) | 0,07178 | 0,00839 |
| | RMSE simétrico (unidades da GT) | 0,02789 | 0,00173 |
| `2-yoshi` girado em ângulo arbitrário | Erro e escala finais | — | iguais ao caso acima (diferença de Hausdorff 5 × 10⁻⁸) |
| `1-monkey` | Todas as colunas de `metrics_geometry.csv` | igual ao registro de `code/examples/output/` (diferença máxima 0,0) | igual |

Em testes de rotação aleatória, com a função final, 20 de 20 casos chegaram ao mesmo erro final do par sem rotação, nos dois pares. Cada caso leva cerca de 10 a 13 segundos, incluindo o ICP final, neste computador.

## Consequências

- O `1-monkey` não aciona o ICP (MSE pré-alinhamento 7,3 × 10⁻⁵ < 1 × 10⁻⁴), então não muda.
- Resultados antigos de pares em que o ICP rodou podem mudar. Devem ser refeitos antes de comparação.
- A busca custa tempo a cada execução que aciona o ICP, e a pré-visualização de pares grandes leva alguns segundos.
- Objetos quase simétricos têm vários encaixes igualmente bons. A tolerância de 1% evita trocar a identidade por ruído, mas não escolhe entre simetrias.
- Espelhamento não é tratado (a busca usa só rotações próprias). Escala diferente por eixo também não.
- Malhas parciais ou com muitos buracos podem levar a um encaixe ruim. Não foi testado.
- O ICP continua sem garantia de mínimo global (CC-04). Duas configurações de teste não garantem o melhor encaixe em qualquer caso.

## Validação

- `tests/test_common.py`: os 24 giros são próprios e a identidade vem primeiro; a identidade é mantida para formas que já coincidem; três rotações arbitrárias são encontradas na partida; o ICP alinha três rotações arbitrárias com escala 2 e erro abaixo de `1e-6`; a busca é determinística.
- `tests/test_outputs.py`: a pré-visualização desfaz uma rotação arbitrária combinada com escala e translação.
- Pipeline completo do `1-monkey`, do `2-yoshi` e de uma cópia do `2-yoshi` girada em ângulo arbitrário (resultados acima).

## Reavaliar quando

- Houver pares que não convergem com rotações arbitrárias, ou que dependam da escolha entre simetrias.
- For necessário tratar malhas espelhadas ou escalas diferentes por eixo.
- O tempo da busca limitar o uso na interface.
