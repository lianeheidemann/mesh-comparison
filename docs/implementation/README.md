# Implementação — testes e validação

O que os testes cobrem, o que falta validar e as evoluções possíveis. Os módulos estão descritos na [visão geral](../README.md#user-content-módulos).

## O que já é testado

| Teste | Cobre | Não cobre |
| --- | --- | --- |
| [`test_geometry.py`](../../code/tests/test_geometry.py) | Métricas de nuvens idênticas e com um ponto deslocado | Malhas completas |
| [`test_common.py`](../../code/tests/test_common.py) | MSE, subamostragem, transformação por caixa delimitadora, escolha da orientação inicial e ICP em nuvens com rotações arbitrárias | Convergência do ICP em casos gerais |
| [`test_prepare.py`](../../code/tests/test_prepare.py) | Gatilho do ICP, exportação na escala de entrada e colunas da transformação | Geometrias variadas |
| [`test_heatmap.py`](../../code/tests/test_heatmap.py) | Escala no percentil 95 | Imagem renderizada |
| [`test_perceptual.py`](../../code/tests/test_perceptual.py) | PSNR de imagens idênticas e máscara vazia, recorte e estatísticas | LPIPS e SSIM |
| [`test_rendering.py`](../../code/tests/test_rendering.py) | Renderer reutilizado igual a renders avulsos; ignorado sem OpenGL offscreen | Comparação com o renderer original |
| [`test_device.py`](../../code/tests/test_device.py) | Escolha entre CPU e CUDA, com simulações | GPU real |
| [`test_gui_config.py`](../../code/tests/test_gui_config.py), [`test_gallery.py`](../../code/tests/test_gallery.py), [`test_outputs.py`](../../code/tests/test_outputs.py) | Configuração, progresso, galeria, leitura das saídas e ajuste da RM à GT na pré-visualização | Janela e visualizador 3D |
| [`test_worker.py`](../../code/tests/test_worker.py) | Pipeline geométrico em subprocesso, como na interface | Janela |
| [`test_output_schema.py`](../../code/tests/test_output_schema.py) | Colunas dos CSVs dos dois pipelines, comparadas com `code/examples/output/metrics/` | Valores científicos |

O [CI](../../.github/workflows/ci.yml) roda Ruff, pytest e um teste de importação. Os pipelines são executados com configuração reduzida (320 × 240 px e 2 vistas em CPU). O CI **não** verifica valores científicos, a configuração padrão, CUDA nem a janela da interface.

Os comandos para rodar as verificações localmente estão em [Tests](../../code/README.md#user-content-tests). Última execução registrada: 28/12/2026, no Windows, com 51 testes aprovados e nenhum erro do Ruff; o CI da `main` também passou nesse dia.

## O que falta validar

| Caso | O que comprovar | Prioridade |
| --- | --- | --- |
| Malhas idênticas | Métricas próximas de zero, sem ICP | Alta |
| Translação e rotação conhecidas | MSE antes e depois do ICP e transformação coerentes | Alta |
| Escala uniforme | Diferença de tamanho distinguível do efeito do ICP com escala | Alta |
| Densidades de vértices diferentes | Viés das distâncias entre vértices | Alta |
| Espelhamento, simetrias, malhas parciais e tamanhos muito diferentes (além dos pares testados) | ICP converge sem encolher a RM ([ADR-0001](../harness/adr/0001-orientacao-inicial-do-icp.md)) | Alta |
| Buracos e superfícies incompletas | Robustez e localização dos erros | Alta |
| Deformação localizada | Heatmap e métricas coerentes com a região alterada | Alta |
| Renderização offscreen | PNGs consistentes com câmeras e parâmetros | Alta |
| LPIPS, PSNR e SSIM em várias vistas | Máscaras, valores-limite e estabilidade | Alta |
| Uso da interface | Abertura, execução e cancelamento | Média |
| CUDA e CPU | Dispositivo real, avisos, metadados e diferenças numéricas | Média |

Os critérios de aceitação estão na [matriz T-01 a T-10](../harness/CONTRATOS-CIENTIFICOS.md) dos contratos. Separe testes rápidos dos pesados e registre sistema, driver, resolução, tolerâncias, câmeras e versões. Passar em um teste sintético não demonstra equivalência entre CPU e GPU nem entre sistemas.

## Exemplo mínimo

Com o pacote instalado, este código verifica que nuvens idênticas têm distância zero. Ele não valida o ICP nem malhas completas.

```python
# Verifica que nuvens de pontos idênticas têm distância geométrica nula
import numpy as np
from meshcomparison.geometry.metrics import compute_metrics

points = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
result = compute_metrics(points, points.copy())

assert np.isclose(result["chamfer_mean"], 0.0)
assert np.isclose(result["hausdorff"], 0.0)
assert np.isclose(result["rmse"], 0.0)
```

## Evoluções possíveis

- Amostragem uniforme da superfície.
- Análise topológica.
- Escolha entre ICP com e sem escala.
- PSNR RGB convencional, como métrica separada.

Todas mudam a metodologia: exigem aprovação, ADR e testes de regressão, conforme os [contratos científicos](../harness/CONTRATOS-CIENTIFICOS.md).

## Critérios de conclusão

- [ ] Casos geométricos controlados automatizados.
- [ ] Uma execução completa dos dois pipelines com saídas verificadas.
- [ ] GPU e interface testadas em ambiente real e documentadas.
- [ ] Parâmetros, tolerâncias e comandos de reprodução registrados.
- [ ] Exceções conhecidas documentadas, sem mascarar falhas.
