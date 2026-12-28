# `04_data`

Separated storage for datasets across lifecycle stages (data files themselves are gitignored).

- `raw/`: Immutable external/raw datasets (never edited in place, never committed).
- `synthetic/`: Datasets generated deterministically by `src/` simulators (optionally track `SHA-256` checksums in experiment notes).
- `processed/`: Cleaned or feature-engineered tables derived from `raw/` or `synthetic/`.
