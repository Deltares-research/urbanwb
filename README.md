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
