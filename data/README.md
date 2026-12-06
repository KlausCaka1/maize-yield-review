# Frozen input data

These three files were recovered losslessly from the original notebook's embedded gzip/base64 snapshots; SHA-256 values match its recorded hashes. They are the inputs used for the supplied analysis, not fresh downloads or a reconstruction of historical release vintages.

| File | Description |
|---|---|
| `yields.csv` | USDA NASS county corn-grain yields (BU/ACRE), 1980–2024. |
| `weather.csv` | NOAA county-level monthly feature aggregates (April–July), 2000–2024. |
| `raw_source_manifest.csv` | Raw source URLs and SHA-256 checksums. |
| `input_hashes.json` | Checksums for the three exact input snapshots. |

Sources: [USDA NASS Quick Stats](https://www.nass.usda.gov/Quick_Stats/); [pinned USDA mirror](https://github.com/ProductOfAmerica/usda-county-yields/tree/9aac7d9d76921af42d94a828d3460da9c0a12a07); [NOAA NCEI nClimGrid-Daily v1](https://doi.org/10.25921/c4gt-r169); [NOAA access directory](https://www.ncei.noaa.gov/data/nclimgrid-daily/access/averages/). Retain source attribution and confirm redistribution terms before public release. The repository code license does not override third-party data terms.

For exact variable definitions, coverage requirements and county matching, see `../source/inputs.py` and `../results/README.txt`.
