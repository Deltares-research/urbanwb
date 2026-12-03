# Urban water balance model

The `urbanwb` model is a lumped conceptual multi-reservoir hydrological model that quickly
simulates dominant hydrological processes of an urban water system.

The main documentation can be found at
https://publicwiki.deltares.nl/display/AST/Urban+Water+balance+model.

This model was proposed by Toine Vergroesen (Deltares) in 2012. Wenxing Zhang converted the
original Excel version into this Python module.

To install the package, please do "pip install -e ." with cmd in the package root directory.

The implementation is organized into `core` (model execution and input/output),
`config` (parameter readers and validation), `simulation` (batch and scenario
runs), `analysis` (water-balance and event analysis), and `utils` (shared
calculators, selectors, logging, and SDF tools). The original top-level module
imports remain available for compatibility.

The model is available under the MIT license.

## Git hooks

With [uv](https://docs.astral.sh/uv/getting-started/installation/) installed,
run these commands from the repository root:

```sh
uv sync --python 3.11 --extra dev
uv tool install prek
prek install
```

The hooks in [prek.toml](prek.toml) run Ruff linting with safe auto-fixes, Ruff
formatting, file-format validation, and checks for whitespace, merge conflicts,
private keys, case conflicts, and broken symlinks. The large-file limit is
10 MiB to accommodate the existing model-input CSV files (up to about 8.4 MiB).
Ruff uses the project's development environment and configuration.

Hooks run on staged files when committing. If a hook modifies files, review
the changes, stage them again, and retry the commit. To check the entire
repository manually:

```sh
prek run --all-files
```

This command can modify existing files and report pre-existing lint problems.

## Dependency updates

[Dependabot](.github/dependabot.yml) checks Python dependencies monthly and
groups version updates into a single pull request, following Ribasim's monthly
update cadence. It uses uv to update the project dependencies and lockfile,
including development dependencies. The configuration takes effect once it
reaches the default branch. Updates require review and are not auto-merged.
