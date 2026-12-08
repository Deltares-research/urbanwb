# Agent instructions

UrbanWB is a Python lumped conceptual hydrological model. See [README.md](README.md) for the package overview, [pyproject.toml](pyproject.toml) for supported Python and development dependencies, and [uv.lock](uv.lock) for the locked environment.

## Repository layout

- `urbanwb/`: the package. It is intentionally flat, without subpackages:
  - `model.py`, `runner.py`, `io.py`: model assembly, the simulation loop, and forcing and parameter loading.
  - `main.py`, `run.py`: single, batch, and scenario runs.
  - `pavedroof.py`, `closedpaved.py`, `openpaved.py`, `unpaved.py`, `unsaturatedzone.py`, `groundwater.py`, `sewersystem.py`, `openwater.py`, `measure.py`: one module per water-balance component.
  - `read_parameter_base.py`, `read_parameter_measure.py`: parameter readers and validation.
  - `waterbalance_checker.py`, `getconstants.py`, `sdf_curve.py`: water-balance checks and event analysis.
  - `selector.py`, `gwlcalculator.py`, `setlogger.py`: shared lookups, calculators, and logging.
  - `data/`: packaged soil and evapotranspiration parameter tables, read by `selector.py`.
- `tests/`: pytest tests; test inputs are under `input/`.
- `examples/input/`: example model inputs; `examples/test/`: example run scripts.

`main.py`, `run.py`, `getconstants.py`, `sdf_curve.py`, and `read_parameter_base.py` are also [Fire](https://github.com/google/python-fire) command-line interfaces, run as `python -m urbanwb.<module>`; their function signatures are part of that interface.

## Environment and checks

Use Python 3.11 or newer, as declared in `pyproject.toml`, and install [uv](https://docs.astral.sh/uv/getting-started/installation/). From the repository root:

```sh
uv python install 3.11
uv sync --python 3.11 --extra dev
uv run python -m pytest
uv run prek run --all-files
```

`uv run prek run --all-files` runs the hooks in [prek.toml](prek.toml): Ruff linting with safe auto-fixes, Ruff formatting, and file checks such as TOML validation of the `.ini` model configurations and trailing whitespace. The hooks can modify files; review and stage those changes. Run `uv run prek install` once to run them on every commit.

In VS Code, select the environment created by uv (`.venv\Scripts\python.exe` on Windows).

## Conventions

- Add or update focused tests in `tests/test_*.py` when changing behavior.
- Add new code to the relevant top-level module in `urbanwb/`; the package is intentionally flat.
- Follow the Ruff lint rules configured in `pyproject.toml` and keep the code Ruff-formatted; the hooks check both.
- Keep this guide concise; use the README and project configuration as the sources of truth rather than duplicating their details.

## GitHub communication

Use the [UrbanWB repository](https://github.com/Deltares-research/urbanwb) for issues and pull requests and the [Team Hydro Core board](https://github.com/orgs/Deltares/projects/138/views/3) for planning.

- Explain the origin of a new issue in one sentence, for example a review finding or a failing model.
- Apply relevant existing labels to new issues and PRs; check `gh label list` for available labels.
- Open PRs as drafts (`gh pr create --draft`) and include `Closes #<number>` for the issue they resolve. Let the contributor you are assisting mark the PR ready for review.
- Start issue bodies, PR descriptions, comments, and reviews with a short summary that points to the expanded details below. Put the full explanation in a collapsible section and end with an attribution identifying the agent, since GitHub posts under the contributor's account:

  ```md
  Short summary. Full details are folded below.

  <details>
  <summary>Expand for full details</summary>

  Detailed explanation.

  </details>

  Generated with <agent>.
  ```

- Exclude session-only details such as local filesystem paths, temporary branch names, and abandoned attempts.
