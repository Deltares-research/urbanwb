# Urban water balance model

The `urbanwb` model is a lumped conceptual multi-reservoir hydrological model that quickly
simulates dominant hydrological processes of an urban water system.

The [documentation](https://deltares-research.github.io/urbanwb/) covers
installation, inputs, model concepts, measures, and analysis. Its
[source](https://github.com/Deltares-research/urbanwb/tree/main/docs) is in this
repository. The original
[Deltares public wiki](https://publicwiki.deltares.nl/spaces/AST/pages/137957361/Urban+Water+balance+model)
provides additional background.

This model was proposed by Toine Vergroesen (Deltares) in 2012. Wenxing Zhang converted the
original Excel version into this Python module.

The model is available under the MIT license.

## Quick start

With Python 3.11 or newer, install from a checkout and run the example from
the repository root:

```sh
python -m pip install -e .
python -m urbanwb.main save_to_csv examples/input/ep_ts.csv examples/input/ep_neighbourhood.ini examples/input/ep_measure.ini results/example.csv
```

The run writes a CSV and a log with water-balance statistics. The example
uses an adaptation measure; see the documentation for preparing inputs and
running without a measure.

## Contributing

See the [contributing guide](docs/contributing/index.qmd)
for the code layout, development checks, and documentation builds.
