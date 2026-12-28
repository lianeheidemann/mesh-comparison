<p align="center">
  <img src="docs/assets/mesh-comparison-logo.svg" width="180" alt="Mesh Comparison logo">
</p>

<h1 align="center">Mesh Comparison: Mesh Evaluation</h1>

<p align="center">
  <a href="https://github.com/lianeheidemann/mesh-comparison/actions/workflows/ci.yml">
    <img
      src="https://img.shields.io/github/actions/workflow/status/lianeheidemann/mesh-comparison/ci.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=CI%20%2F%20Build&labelColor=315f7d"
      alt="CI Build Status"
    />
  </a>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Python-3B4A5A?style=flat-square&logo=python&logoColor=white"><img src="https://img.shields.io/badge/Python-61778E?style=flat-square&logo=python&logoColor=white" alt="Python"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/NumPy-3B4A5A?style=flat-square&logo=numpy&logoColor=white"><img src="https://img.shields.io/badge/NumPy-61778E?style=flat-square&logo=numpy&logoColor=white" alt="NumPy"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Trimesh-3B4A5A?style=flat-square"><img src="https://img.shields.io/badge/Trimesh-61778E?style=flat-square" alt="Trimesh"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Open3D-3B4A5A?style=flat-square"><img src="https://img.shields.io/badge/Open3D-61778E?style=flat-square" alt="Open3D"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/PyTorch-3B4A5A?style=flat-square&logo=pytorch&logoColor=white"><img src="https://img.shields.io/badge/PyTorch-61778E?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/LPIPS-3B4A5A?style=flat-square"><img src="https://img.shields.io/badge/LPIPS-61778E?style=flat-square" alt="LPIPS"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/PySide6-3B4A5A?style=flat-square"><img src="https://img.shields.io/badge/PySide6-61778E?style=flat-square" alt="PySide6"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/PyVista-3B4A5A?style=flat-square"><img src="https://img.shields.io/badge/PyVista-61778E?style=flat-square" alt="PyVista"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/PyVistaQt-3B4A5A?style=flat-square"><img src="https://img.shields.io/badge/PyVistaQt-61778E?style=flat-square" alt="PyVistaQt"></picture>
</p>

Mesh Comparison is a **Python desktop application** for comparing a ground-truth mesh (GT) with a reconstructed mesh (RM). Its interface provides 3D visualization, geometric deviation metrics, heatmaps, and perceptual comparison across multiple camera views. It evaluates **one GT/RM pair per run**.

<p align="center">
  <img src="assets/interface/evaluate-meshe-preview-v1.webp">
</p>

### Table of contents

- [Evaluation criteria](#user-content-evaluation-criteria)
- [Example results](#user-content-example-results)
  - [Geometric metric](#user-content-geometric-metric-snapshot)
  - [Perceptual summary](#user-content-perceptual-summary--desktop-screenshot)
- [Technologies](#user-content-technologies)
- [Workspace layout](#user-content-workspace-layout)
- [Getting started](#user-content-getting-started)
- [Scope and limitations](#user-content-scope-and-limitations)
- [Agent Harness for Scientific Integrity](#user-content-agent-harness-for-scientific-integrity)
- [Interface](#user-content-interface)
- [License and credits](#user-content-license-and-credits)

---

<img width="100%" src="docs/assets/how-the-code-works.svg" alt="Architecture of the geometric and perceptual evaluation pipelines used by the desktop interface">

The diagram shows the **evaluation flow**; [How it works](code/README.md#user-content-how-it-works) explains each step.

## Evaluation criteria

| Criterion | Methods | Assesses |
| --- | --- | --- |
| **Geometric fidelity** | Chamfer, Hausdorff, RMSE (lower is better) | How close the vertices of the two meshes are |
| **Alignment** | Conditional ICP | Pose correction before measuring; a preparation step, **not** a quality score |
| **Localized deviations** | Distance heatmap | **Where** the surfaces diverge |
| **Perceptual similarity** | PSNR, SSIM (higher is better), LPIPS (lower is better) | Visual similarity under matched camera views |

Mesh Comparison **does not generate meshes from images**; it evaluates a supplied GT/RM pair. Results are comparable only with the same GT, preparation, cameras and parameters.

## Example results

Recorded run with the repository's sample meshes and 100 camera views. ICP alignment was skipped because the pre-alignment MSE was below the threshold. The [full example report](docs/results/README.md) (in Portuguese) has all metrics and views.

### Geometric metric snapshot

Values in the original GT mesh units; lower is better.

| Metric | Result |
| --- | ---: |
| Mean Chamfer distance | 0.00706686 |
| Symmetric Hausdorff distance | 0.308021 |
| Symmetric RMSE | 0.0322591 |

### Perceptual summary — desktop screenshot

<p align="center">
  <img src="assets/interface/perceptual-summary-example.png" width="100%" alt="Screenshot of the Mesh Comparison desktop Results tab, showing LPIPS, PSNR (dB), and SSIM perceptual summary statistics across evaluated camera views">
</p>

*Results tab for the sample meshes.* The screenshot was recorded separately, and its rounded values differ slightly from the [recorded example results](docs/results/README.md).

<table>
  <tr>
    <td width="50%" align="center">
      <strong>Ground-truth mesh (GT)</strong><br>
      <img src="assets/readme/gt_ortho.png" width="100%" alt="Orthographic render of the ground-truth mesh">
    </td>
    <td width="50%" align="center">
      <strong>Aligned reconstructed mesh (RM)</strong><br>
      <img src="assets/readme/rm_aligned_ortho.png" width="100%" alt="Orthographic render of the aligned reconstructed mesh">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <strong>Geometric distance heatmap</strong><br>
      <img src="assets/readme/gt_heatmap_ortho.png" width="70%" alt="Geometric distance heatmap on the ground-truth mesh">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <strong>Perceptual comparison — view 1</strong><br>
      <img src="assets/readme/pair_view001.png" width="100%" alt="Side-by-side perceptual comparison of GT and RM for view 1">
    </td>
  </tr>
</table>

## Technologies

| Technology | Reference version (Windows CUDA snapshot) | Purpose |
| --- | --- | --- |
| Python | 3.12 | Application runtime |
| PySide6 | 6.12.0 | Desktop interface |
| PyVista / PyVistaQt | 0.49.1 / 0.13.1 | Interactive 3D viewer |
| Trimesh / Open3D | 5.1.1 / 0.20.0 | Mesh loading and ICP alignment |
| NumPy / SciPy | 2.5.4 / 1.18.1 | Geometric and numerical calculations |
| pyrender | 0.1.45 | Rendering for visual comparison |
| PyTorch / torchvision | 2.11.0+cu128 / 0.26.0+cu128 | LPIPS computation, with CUDA support |
| LPIPS / scikit-image | 0.1.4 / 0.26.0 | Perceptual image metrics |
| Matplotlib / imageio | 3.11.2 / 2.38.1 | Heatmaps and image output |
| pandas | 3.0.6 | Metrics and CSV reports |

Versions come from the [Windows CUDA snapshot](code/environments/requirements-windows-cu128.txt). The Conda environment pins only PyTorch, torchvision and LPIPS; see [Install](code/README.md#user-content-install).

## Workspace layout

```text
mesh-comparison/
├── code/                      # Python package, tests, sample data and environments (see code/README.md)
├── assets/                    # Interface screenshots, previews and README images
├── docs/
│   ├── harness/               # Agent Harness, scientific contracts and roadmap
│   ├── implementation/        # Existing tests, validation plan and evolution
│   ├── results/               # Recorded example run
│   ├── archived/              # Historical READMEs (not current instructions)
│   └── assets/
├── AGENTS.md                  # Repository-wide coding agent instructions
├── CLAUDE.md, CODEX.md        # Pointers to AGENTS.md
├── LICENSE
└── README.md
```

## Getting started

Installation, running, a walkthrough with the sample meshes, how the pipelines work, their outputs and parameters, tests and troubleshooting are in **[code/README.md](code/README.md)**. The [documentation index](docs/README.md) (in Portuguese) covers the architecture and the other guides.

## Scope and limitations

- STL files do not store physical units; distances use the units of the GT mesh.
- Distances are measured between vertices, not surfaces, so vertex density affects the results.
- Similarity ICP starts from the best of 624 candidate orientations over all rotations, and can still converge to a poor local minimum when the start is far from the answer. Changes to it require approval (CC-04; see [ADR-0001](docs/harness/adr/0001-orientacao-inicial-do-icp.md)).
- Systematic validation on controlled meshes is still pending; see the [validation plan](docs/implementation/README.md).

## Agent Harness for Scientific Integrity

Coding agents such as Codex and Claude Code must follow [AGENTS.md](AGENTS.md), which `CLAUDE.md` and `CODEX.md` point to, and the [Scientific Contracts (CC-01–CC-13)](docs/harness/CONTRATOS-CIENTIFICOS.md). Changes to metrics, alignment, cameras or outputs require human approval and regression tests. These rules support scientific integrity but do not prove it. See the [Harness documentation](docs/harness/README.md) for the current status.

## Interface

<img src="assets/interface/interface-v2.png">

## License and credits

This repository is a fork of [ThiagoFigueiroRibeiro/MeshComparison](https://github.com/ThiagoFigueiroRibeiro/MeshComparison). The modifications in this fork are proprietary; see [LICENSE](LICENSE). Code derived from the original project remains the property of its author.

