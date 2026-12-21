# PyTorch Playground

A workspace for PyTorch experiments, primarily in Jupyter notebooks, with reusable
Python code and scripts for experiments that should run outside a notebook.

## Project layout

- `notebooks/` — exploratory notebooks; keep reusable logic in `src/`.
- `src/torch_playground/` — importable project code.
- `scripts/` — command-line entry points and standalone jobs.
- `tests/` — automated tests for reusable code.
- `data/` — local datasets, organized into `raw/`, `interim/`, and `processed/`.
- `models/` — local checkpoints and exported model files.
- `outputs/` — generated plots, logs, and experiment results.

Local data and generated model/output files are ignored by Git.

## Setup

Use an existing Conda environment that has PyTorch installed. Find available
environments and activate the one you want to use:

```bash
conda env list
conda activate dl
python -c "import torch; print(torch.__version__)"
```

Then install the project and its notebook/development tools from
[`requirements.txt`](requirements.txt) into that active environment:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The project declares PyTorch as a dependency; pip will use the installed
environment's PyTorch when it satisfies that requirement. If you need to set up
a different environment, see the
[official PyTorch instructions](https://pytorch.org/get-started/locally/).

Start JupyterLab with:

```bash
jupyter lab
```

Run scripts from the repository root, for example:

```bash
python scripts/example.py
```

Run tests with:

```bash
pytest
```
