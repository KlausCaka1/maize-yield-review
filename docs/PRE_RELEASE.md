# Pre-release checklist

- [ ] Confirm author names, order, affiliation/ORCID and institutional/coauthor permissions.
- [ ] Populate `CITATION.cff.example`, rename to `CITATION.cff`, and validate the metadata.
- [ ] Select an approved code license (MIT or BSD-3-Clause are candidates); add the actual `LICENSE` file, after confirming ownership. Check data redistribution terms separately.
- [ ] Reproduce the complete notebook in a clean environment with recorded dependency versions, record the resolved environment, and compare regenerated tables to `results/tables_csv/` within justified numerical tolerance. PDF bytes may differ due to metadata.
- [ ] Confirm the manuscript's figure/table numbering, claims and data/code availability statement.
- [ ] Check the target journal's current author guide and review anonymity policy; remove identifying metadata from a reviewer copy if required.
- [ ] Create a GitHub release (e.g. `v1.0.0`) once verified. Archive the release with Zenodo, confirm DOI and metadata, and cite the archived version in the manuscript.

This package preserves the supplied result files and moves exact frozen inputs out of the notebook. The scientific code is unchanged apart from input loading; execution outputs are cleared. No new model run or raw-source reconstruction was performed during packaging. The original software configuration is in `results/audit/configuration.json`; the original environment did not record `threadpoolctl` or transitive dependency versions.
