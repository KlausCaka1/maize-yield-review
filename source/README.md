# Optional raw-source reconstruction

The `inputs.py` script is extracted verbatim from the original notebook's reference extraction section. The normal analysis does not require this procedure.

Stage the USDA mirror under `source/yields/` and check out commit `9aac7d9d76921af42d94a828d3460da9c0a12a07`. Stage NOAA raw files under `source/noaa/` using filenames and URLs from `data/raw_source_manifest.csv`. Verify raw file checksums against that manifest before extraction. `python source/inputs.py` writes into `data/` and may overwrite the supplied snapshots; run in a separate disposable copy of the repository. Compare the rebuilt files to the frozen SHA-256 values. The source reconstruction has not been rerun as part of this packaging step.
