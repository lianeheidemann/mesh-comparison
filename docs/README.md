# Documentação — Mesh Comparison

| Para | Consulte |
| --- | --- |
| Instalar, rodar, testar e resolver problemas; entender o código | [code/README.md](../code/README.md) |
| Ver o que é testado e o que falta validar | [Implementação e validação](implementation/README.md) |
| Ver métricas e imagens de uma execução | [Resultados de exemplo](results/README.md) |
| Ver as malhas de exemplo e suas licenças | [`LICENSE.md` das amostras](../code/data/01-01-2027-claude-opus-5_6/LICENSE.md) |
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

O pacote fica em `code/src/meshcomparison/`. A função de cada módulo está no [layout do código](../code/README.md#user-content-layout).
