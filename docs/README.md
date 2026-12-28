# Documentação — Mesh Comparison

| Para | Consulte |
| --- | --- |
| Instalar, rodar e resolver problemas | [README principal](../README.md#user-content-installation) |
| Ver o que é testado e o que falta validar | [Implementação e validação](implementation/README.md) |
| Ver métricas e imagens de uma execução | [Resultados de exemplo](results/README.md) |
| Ver as malhas de exemplo e suas licenças | [`code/data/sample/LICENSE.md`](../code/data/sample/LICENSE.md) |
| Conferir definições e fórmulas | [Contratos científicos](harness/CONTRATOS-CIENTIFICOS.md) |
| Trabalhar com agentes de código | [AGENTS.md](../AGENTS.md), [Agent Harness](harness/README.md) e [referências](harness/REFERENCIAS.md) |
| Estudar conceitos de avaliação de malhas 3D, fontes e chamadas de publicação | Repositório privado [`mesh-comparison-article`](https://github.com/lianeheidemann/mesh-comparison-article) ([avaliação geométrica](https://github.com/lianeheidemann/mesh-comparison-article/tree/main/avaliacao-geometrica)) |
| Consultar READMEs antigos | [`archived/`](archived/README-v1.md), apenas como histórico |

## Arquitetura

```mermaid
flowchart LR
    GT["Malha de referência (GT)"] --> INPUTS["Entradas e configuração"]
    RM["Malha reconstruída (RM)"] --> INPUTS
    GUI["Interface desktop PySide6"] --> RUNNER["QProcess e worker por pipeline"]
    API["API Python: run_pipeline"] --> GEO["Pipeline geométrico"]
    API --> PER["Pipeline perceptual"]
    RUNNER --> GEO
    RUNNER --> PER
    INPUTS --> GEO
    INPUTS --> PER
    GEO --> GEOPREP["Preparação das malhas: normalização e ICP condicional"]
    PER --> PERPREP["Preparação das malhas: normalização e ICP condicional"]
    GEOPREP --> GEOM["Chamfer, Hausdorff, RMSE e mapa de calor"]
    PERPREP --> PERCEPT["Renderizações multivista: LPIPS, PSNR e SSIM"]
    GEOM --> OUT["Resultados: CSV, PLY e PNG"]
    PERCEPT --> OUT
    OUT --> VIEW["GUI: visualizador 3D, galeria e resultados"]
```

A interface executa os pipelines selecionados um por vez, em processos filhos. A API Python (`run_pipeline`) chama os mesmos módulos diretamente e serve para desenvolvimento e testes.

## Módulos

O pacote fica em `code/src/meshcomparison/`:

- **`common/`**: carregamento, preparo (`prepare.py`: normalização, MSE, ICP e exportação), distâncias, renderização e escolha do dispositivo para LPIPS.
- **`geometry/`**: métricas geométricas, heatmap e pipeline.
- **`perceptual/`**: câmeras, LPIPS/PSNR/SSIM e pipeline multivista.
- **`gui/`**: janela e painéis, configuração, supervisão (`runner.py`), processo filho (`worker.py`), leitura das saídas e visualizador 3D.
