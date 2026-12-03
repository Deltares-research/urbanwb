# Agent instructions

UrbanWB is a Python lumped conceptual hydrological model. See [README.md](README.md) for the package overview, [pyproject.toml](pyproject.toml) for supported Python and development dependencies, and [uv.lock](uv.lock) for the locked environment.

## Repository layout

- `urbanwb/core/`: model execution and input/output.
- `urbanwb/config/`: parameter readers and validation.
- `urbanwb/simulation/`: batch and scenario runs.
- `urbanwb/analysis/`: water-balance and event analysis.
- `urbanwb/utils/`: shared calculators, selectors, logging, and SDF tools.
- Top-level modules in `urbanwb/`: compatibility imports for the original API.
- `tests/`: pytest tests; test inputs are under `input/`.
- `examples/input/`: example model inputs; `examples/test/`: example run scripts.

## Environment and checks

Use Python 3.11 or newer, as declared in `pyproject.toml`, and install [uv](https://docs.astral.sh/uv/getting-started/installation/). From the repository root:

```sh
uv python install 3.11
uv sync --python 3.11 --extra dev
uv run python -m pytest
uv run ruff check .
```

In VS Code, select the environment created by uv (`.venv\Scripts\python.exe` on Windows).

## Conventions

- Add or update focused tests in `tests/test_*.py` when changing behavior.
- Keep new implementation in the relevant subpackage and preserve the top-level compatibility imports.
- Follow the Ruff lint rules configured in `pyproject.toml`.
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
