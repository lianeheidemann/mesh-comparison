# Mesh Comparison — code

The `meshcomparison` Python package compares a ground-truth mesh (GT) with a reconstructed mesh (RM). It computes geometric metrics, a heatmap and perceptual metrics, and has a desktop interface. This file explains the code and how to run it; the [main README](../README.md) has the overview, example results and limitations.

## Contents

- [Layout](#user-content-layout)
- [Install](#user-content-install)
- [Run](#user-content-run)
- [Try it with the samples](#user-content-try-it-with-the-samples)
- [How it works](#user-content-how-it-works)
  - [Geometric pipeline](#user-content-geometric-pipeline)
  - [Perceptual pipeline](#user-content-perceptual-pipeline)
- [Parameters](#user-content-parameters)
- [Python API](#user-content-python-api)
- [Tests](#user-content-tests)
- [Troubleshooting](#user-content-troubleshooting)

## Layout

```text
code/
├── src/meshcomparison/
│   ├── common/        # Loading, preparation (prepare.py: normalization, MSE, ICP, export), distances, rendering, LPIPS device
│   ├── geometry/      # Geometric metrics, heatmap and pipeline
│   ├── perceptual/    # Cameras, LPIPS/PSNR/SSIM and the multi-view pipeline
│   └── gui/           # Window and panels, RunConfig, runner.py (supervision), worker.py (child process), outputs, 3D viewer
├── tests/             # pytest suite
├── data/              # Samples in 01-01-2027-claude-opus-5_6/: 1-monkey-test, 2-shiba to 5-dinossauro, LICENSE.md
├── examples/output/   # Recorded example results, used by the tests
├── environments/      # Conda environment and Windows CUDA snapshot
└── pyproject.toml
```

## Install

You need Windows with [Anaconda or Miniconda](https://www.anaconda.com/download) and Git, and a desktop session with OpenGL. An NVIDIA GPU is optional and only speeds up LPIPS.

Do this once, in **Anaconda Prompt**:

```bat
git clone https://github.com/lianeheidemann/mesh-comparison.git
cd mesh-comparison\code
conda env create -f environments/environment.yml
conda activate meshEval
python -m pip install -e . --no-deps
```

If you already have the repository, enter its `code` folder with `cd /d <path to mesh-comparison>\code`. These commands only work **inside the `code` folder**.

The [Conda environment](environments/environment.yml) pins only `torch==2.15.0`, `torchvision==0.29.2` and `lpips==0.1.4`, because torch 2.16 cannot load the LPIPS weights.

<details>
<summary><strong>Alternative: pinned versions with CUDA 12.8 (NVIDIA GPU)</strong></summary>

With Python 3.12, run inside the `code` folder instead of the Conda commands:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r environments/requirements-windows-cu128.txt
python -m pip install -e . --no-deps
```

Later, activate it with `.venv\Scripts\activate` instead of `conda activate meshEval`.

</details>

## Run

```bat
conda activate meshEval
mesh-gui
```

The window opens separately, and the prompt returns without a message. If no window appears, run `python -m meshcomparison.gui`, which prints errors in the prompt.

## Try it with the samples

1. In **Ground truth (GT)**, select `code/data/01-01-2027-claude-opus-5_6/1-monkey-test/gt.stl`.
2. In **Reconstruction (RM)**, select `code/data/01-01-2027-claude-opus-5_6/1-monkey-test/mod.stl`.
3. Choose a **new output folder**, so earlier results are not overwritten.
4. Keep **Geometric** and **Perceptual** enabled, and **Compute device (LPIPS)** on **Auto — prefer CUDA**.
5. Click **Run evaluation**.

Before the run, the viewer shows the RM scaled and centred on the GT, for display only. After the run, it shows the RM aligned by ICP and the heatmap; the **Results** tab shows perceptual statistics and images. Compare the CSVs with the [recorded example metrics](examples/output/metrics/); small differences, especially between CPU and GPU, are possible.

Only `1-monkey-test` has recorded reference results. `2-shiba`, `3-bust`, `4-house` and `5-dinossauro` each have a GT, a reconstructed mesh (`mod-*.stl`, made with Claude Opus 5.6) and a reference image.

## How it works

The interface runs the selected pipelines one at a time: `gui/runner.py` starts a `gui/worker.py` child process for each. Both pipelines prepare the meshes the same way (`common/prepare.py`). Output paths below are relative to the chosen output folder. Definitions and formulas are in the [scientific contracts](../docs/harness/CONTRATOS-CIENTIFICOS.md) (in Portuguese).

### Geometric pipeline

Code: `src/meshcomparison/geometry/`.

1. Normalizes both meshes by the GT bounding-box diagonal.
2. Runs similarity ICP (rotation, translation and uniform scale) only if the pre-alignment MSE exceeds the threshold. The ICP starts from the best of 624 candidate orientations over all rotations ([ADR-0001](../docs/harness/adr/0001-orientacao-inicial-do-icp.md)).
3. Measures symmetric nearest-vertex distances and renders both meshes and the GT heatmap.

| Output | Content |
| --- | --- |
| `metrics/metrics_geometry.csv` | MSE before and after alignment, Chamfer, Hausdorff, RMSE, alignment status and transform; distances in normalized and GT units |
| `aligned/rm_aligned.ply` | Aligned RM in the original GT scale |
| `renders/gt_ortho.png`, `renders/rm_aligned_ortho.png` | Orthographic renders |
| `heatmaps/gt_heatmap_ortho.png`, `heatmaps/gt_heatmap_colored.ply` | Heatmap image and colored mesh |

### Perceptual pipeline

Code: `src/meshcomparison/perceptual/`. It prepares and aligns the meshes in the same way, renders them from camera angles around the object, and computes LPIPS, PSNR and SSIM for each view.

| Output | Content |
| --- | --- |
| `metrics/per_view_metrics.csv` | LPIPS, PSNR, SSIM, camera angle and framing for each view |
| `metrics/metrics_perceptual.csv` | Min, max, 25th/75th percentiles, median and mean of each metric |
| `metrics/run_metadata.csv` | Input paths, alignment, view settings and final transform |
| `aligned/rm_aligned.ply` | Same aligned mesh as the geometric pipeline |
| `renders/gt/`, `renders/rm/`, `renders/pairs/` | Images of the selected views |

## Parameters

The interface uses fixed values from `RunConfig` (`src/meshcomparison/gui/config.py`):

| Parameter | Value |
| --- | --- |
| ICP MSE threshold (alignment runs only above it) | `1e-4` |
| Render size | `1600 × 1200` |
| Camera elevation | `25.264°` |
| Geometric camera azimuth | `-135°` |
| Perceptual views | `100` |
| Views saved as images | `1`, `33`, `66` |
| Camera margin / radius factor | `1.05` / `1.45` |

The Python function `geometry.pipeline.run_pipeline` has different defaults (`azimuth_deg=45`, `elevation_deg=35.264`). Compare runs only with the same explicit parameters.

## Python API

For development and tests. Inside `code`, use separate output folders, because both pipelines write `aligned/rm_aligned.ply`:

```python
from meshcomparison.geometry.pipeline import run_pipeline as run_geometry
from meshcomparison.perceptual.pipeline import run_pipeline as run_perceptual

run_geometry("data/01-01-2027-claude-opus-5_6/1-monkey-test/gt.stl", "data/01-01-2027-claude-opus-5_6/1-monkey-test/mod.stl", "output/geometry",
             width=320, height=240)
run_perceptual("data/01-01-2027-claude-opus-5_6/1-monkey-test/gt.stl", "data/01-01-2027-claude-opus-5_6/1-monkey-test/mod.stl", "output/perceptual",
               num_views=10, save_views=(1, 5, 10), width=320, height=240, device="cpu")
```

These are quick settings, not the interface's: do not compare a 10-view summary with a 100-view one.

## Tests

From the activated environment, inside `code`:

```bat
ruff check .
pytest
```

GitHub Actions runs the same checks with reduced settings. They do not verify scientific values, CUDA or the GUI window; see [what is tested](../docs/implementation/README.md).

## Troubleshooting

- **`EnvironmentFileNotFound` or `does not appear to be a Python project`**: the prompt is not in the `code` folder. Run `cd /d <path to mesh-comparison>\code` and try again.
- **`No module named 'meshcomparison'` after updating the repository**: the project moved to the `code` folder. Enter it and run `python -m pip install -e . --no-deps` again.
- **`prefix already exists`**: the `meshEval` environment already exists. Skip `conda env create` and run `conda activate meshEval`.
- **`mesh-gui` is not found or no window appears**: activate the environment and run `python -m meshcomparison.gui`.
- **`No module named 'PySide6'`**: run `python -m pip install PySide6 pyvista pyvistaqt`.
- **`pyrender` fails to create an offscreen context**: offscreen OpenGL is required. On headless Linux, install `libegl1 libgl1 libglu1-mesa libosmesa6` and set `PYOPENGL_PLATFORM=egl`, as the CI does.
- **`Weights only load failed` when computing LPIPS**: torch is 2.16 or newer. Run `python -m pip install torch==2.15.0 torchvision==0.29.2`.
- **CUDA not available**: expected on CPU-only installs; LPIPS then runs on the CPU, more slowly. Check with `python -c "import torch; print(torch.cuda.is_available())"`. GPU use needs a CUDA build of PyTorch (see the alternative in [Install](#user-content-install) or the [PyTorch selector](https://pytorch.org/get-started/locally/)) and a compatible NVIDIA driver. Only LPIPS uses the GPU.
- **`.fbx` files are not supported**: convert them to STL, OBJ or PLY first.
