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
- [Requirements](#user-content-requirements)
- [Installation](#user-content-installation)
- [Run](#user-content-run)
- [Validate on Windows](#user-content-validate-on-windows)
- [Pipelines](#user-content-pipelines)
  - [Geometric evaluation](#user-content-geometric-evaluation)
  - [Perceptual evaluation](#user-content-perceptual-evaluation)
- [Parameters](#user-content-parameters)
- [Scope and limitations](#user-content-scope-and-limitations)
- [Development](#user-content-development)
  - [Agent Harness for Scientific Integrity](#user-content-agent-harness-for-scientific-integrity)
- [Troubleshooting](#user-content-troubleshooting)
- [Interface](#user-content-interface)
- [License and credits](#user-content-license-and-credits)

---

<img width="100%" src="docs/assets/how-the-code-works.svg" alt="Architecture of the geometric and perceptual evaluation pipelines used by the desktop interface">

The diagram shows the **evaluation flow**. In the desktop app, `gui/runner.py` starts a `gui/worker.py` child process for each selected pipeline; selecting both runs them sequentially.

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

Versions come from the [Windows CUDA snapshot](code/environments/requirements-windows-cu128.txt). The [Conda environment](code/environments/environment.yml) pins only `torch==2.15.0`, `torchvision==0.29.2` and `lpips==0.1.4`, because torch 2.16 cannot load the LPIPS weights.

## Workspace layout

```text
mesh-comparison/
├── code/                      # Everything needed to run the project
│   ├── src/meshcomparison/
│   │   ├── common/            # Shared I/O, alignment and rendering utilities
│   │   ├── geometry/          # Geometric evaluation and heatmaps
│   │   ├── perceptual/        # Multi-view perceptual evaluation
│   │   └── gui/               # Desktop interface and pipeline execution
│   ├── tests/                 # Automated tests
│   ├── data/sample/           # Sample GT/RM pairs (1-monkey, 2-yoshi, 3-shiba) and their licenses
│   ├── examples/output/       # Versioned example results
│   ├── environments/          # Conda and Windows CUDA dependency files
│   └── pyproject.toml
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

## Requirements

- Windows with [Anaconda or Miniconda](https://www.anaconda.com/download) and Git
- A desktop session with OpenGL support
- Optional: an NVIDIA GPU to speed up LPIPS; without one, it runs on the CPU

## Installation

Do this only once. Open **Anaconda Prompt** and run:

```bat
git clone https://github.com/lianeheidemann/mesh-comparison.git
cd mesh-comparison\code
conda env create -f environments/environment.yml
conda activate meshEval
python -m pip install -e . --no-deps
```

If you already have the repository, skip `git clone` and enter its `code` folder with `cd /d <path to mesh-comparison>\code`. The remaining commands only work **inside the `code` folder**.

<details>
<summary><strong>Alternative: pinned versions with CUDA 12.8 (NVIDIA GPU)</strong></summary>

With Python 3.12, run these commands inside the `code` folder instead of the Conda commands above:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r environments/requirements-windows-cu128.txt
python -m pip install -e . --no-deps
```

To start the application later, activate this environment with `.venv\Scripts\activate` instead of `conda activate meshEval`.

</details>

## Run

Each time you want to use the application, open **Anaconda Prompt** and run:

```bat
conda activate meshEval
mesh-gui
```

The window opens separately, and the prompt returns without printing a message. If no window appears, see [Troubleshooting](#user-content-troubleshooting).

## Validate on Windows

Try the application with the sample meshes:

1. In **Ground truth (GT)**, select `code/data/sample/1-monkey/gt.stl`.
2. In **Reconstruction (RM)**, select `code/data/sample/1-monkey/mod.stl`.
3. Choose a **new output folder**, so that earlier results are not overwritten.
4. Keep **Geometric** and **Perceptual** enabled, and **Compute device (LPIPS)** on **Auto — prefer CUDA**.
5. Click **Run evaluation**.

Before the run, the viewer shows the RM scaled and centred on the GT, for display only. After the run, it shows the RM as aligned by ICP and the heatmap; the **Results** tab shows perceptual statistics and images. Compare the generated CSVs with the [recorded example metrics](code/examples/output/metrics/). Small numerical differences, especially between CPU and GPU runs, are possible.

Only `1-monkey` has recorded reference results. The `2-yoshi` and `3-shiba` pairs and their licenses are described in [code/data/sample/LICENSE.md](code/data/sample/LICENSE.md). With `2-yoshi`, ICP currently shrinks the RM, so the metrics for that pair are not yet valid.

## Pipelines

Output paths are relative to the selected output folder. Definitions and formulas are in the [scientific contracts](docs/harness/CONTRATOS-CIENTIFICOS.md) (in Portuguese).

### Geometric evaluation

Code: `code/src/meshcomparison/geometry/`. The pipeline:

1. Normalizes both meshes by the GT bounding-box diagonal.
2. Runs similarity ICP (rotation, translation and uniform scale) only if the pre-alignment MSE exceeds the threshold.
3. Measures symmetric nearest-vertex distances and renders both meshes and the GT heatmap.

| Output | Content |
| --- | --- |
| `metrics/metrics_geometry.csv` | MSE before and after alignment, Chamfer, Hausdorff, RMSE, alignment status and transform; distances in normalized and GT units |
| `aligned/rm_aligned.ply` | Aligned RM in the original GT scale |
| `renders/gt_ortho.png`, `renders/rm_aligned_ortho.png` | Orthographic renders |
| `heatmaps/gt_heatmap_ortho.png`, `heatmaps/gt_heatmap_colored.ply` | Heatmap image and colored mesh |

### Perceptual evaluation

Code: `code/src/meshcomparison/perceptual/`. The pipeline prepares and aligns the meshes in the same way, renders them from camera angles around the object, and computes LPIPS, PSNR and SSIM for each view.

| Output | Content |
| --- | --- |
| `metrics/per_view_metrics.csv` | LPIPS, PSNR, SSIM, camera angle and framing for each view |
| `metrics/metrics_perceptual.csv` | Min, max, 25th/75th percentiles, median and mean of each metric |
| `metrics/run_metadata.csv` | Input paths, alignment, view settings and final transform |
| `aligned/rm_aligned.ply` | Same aligned mesh as the geometric pipeline |
| `renders/gt/`, `renders/rm/`, `renders/pairs/` | Images of the selected views |

## Parameters

The interface uses fixed values, defined in `RunConfig` (`code/src/meshcomparison/gui/config.py`):

| Parameter | Value |
| --- | --- |
| ICP MSE threshold (alignment runs only above it) | `1e-4` |
| Render size | `1600 × 1200` |
| Camera elevation | `25.264°` |
| Geometric camera azimuth | `-135°` |
| Perceptual views | `100` |
| Views saved as images | `1`, `33`, `66` |
| Camera margin / radius factor | `1.05` / `1.45` |

## Scope and limitations

- STL files do not store physical units; distances use the units of the GT mesh.
- Distances are measured between vertices, not surfaces, so vertex density affects the results.
- Similarity ICP can fail when the meshes differ greatly in size and density. In `2-yoshi` (5.9 million RM vertices versus 49 thousand in the GT), it shrinks the RM to a scale of 0.0034. Changing the ICP requires approval (CC-04).
- Systematic validation on controlled meshes is still pending; see the [validation plan](docs/implementation/README.md).

## Development

From the activated environment, inside the `code` folder:

```bat
ruff check .
pytest
```

GitHub Actions runs the same checks. They do not verify the scientific values, CUDA or the GUI window; see [what is tested](docs/implementation/README.md). The [documentation index](docs/README.md) (in Portuguese) covers the architecture and the other guides.

### Agent Harness for Scientific Integrity

Coding agents such as Codex and Claude Code must follow [AGENTS.md](AGENTS.md), which `CLAUDE.md` and `CODEX.md` point to, and the [Scientific Contracts (CC-01–CC-13)](docs/harness/CONTRATOS-CIENTIFICOS.md). Changes to metrics, alignment, cameras or outputs require human approval and regression tests. These rules support scientific integrity but do not prove it. See the [Harness documentation](docs/harness/README.md) for the current status.

## Troubleshooting

<details><summary>Common problems</summary>

- **`EnvironmentFileNotFound` or `does not appear to be a Python project`**: the prompt is not in the `code` folder. Run `cd /d <path to mesh-comparison>\code` and try again.
- **`No module named 'meshcomparison'` after updating the repository**: the project moved to the `code` folder. Enter that folder and run `python -m pip install -e . --no-deps` again.
- **`prefix already exists`**: the `meshEval` environment already exists. Skip `conda env create` and continue with `conda activate meshEval`.
- **`mesh-gui` is not found or no window appears**: activate the environment and run `python -m meshcomparison.gui`, which shows errors in the prompt.
- **`No module named 'PySide6'`**: run `python -m pip install PySide6 pyvista pyvistaqt`.
- **`pyrender` fails to create an offscreen context**: a working offscreen OpenGL setup is required. On headless Linux, install `libegl1 libgl1 libglu1-mesa libosmesa6` and set `PYOPENGL_PLATFORM=egl` (as the CI does).
- **CUDA not available**: expected on CPU-only installs; LPIPS then runs on CPU, just slower. To check, run `python -c "import torch; print(torch.cuda.is_available())"`. GPU use requires a CUDA-enabled PyTorch build (see the alternative in [Installation](#user-content-installation) or the [PyTorch selector](https://pytorch.org/get-started/locally/)) and a compatible NVIDIA driver. Only LPIPS uses this setting; the geometric pipeline does not.
- **`Weights only load failed` when computing LPIPS**: the installed torch is 2.16 or newer. Run `python -m pip install torch==2.15.0 torchvision==0.29.2`.
- **`.fbx` files are not supported**: convert them to STL, OBJ or PLY first.

</details>

## Interface

<img src="assets/interface/interface-v2.png">

## License and credits

This repository is a fork of [ThiagoFigueiroRibeiro/MeshComparison](https://github.com/ThiagoFigueiroRibeiro/MeshComparison). The modifications in this fork are proprietary; see [LICENSE](LICENSE). Code derived from the original project remains the property of its author.

