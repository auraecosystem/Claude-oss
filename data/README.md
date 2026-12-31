# Dataset storage

- `raw/`: immutable source exports. Keep source-specific license and provenance records.
- `processed/`: validated, normalized, deduplicated records and split manifests.

Do not commit large datasets, private data, secrets, or data whose license does not permit redistribution. Use Git LFS or an approved dataset host for large permitted artifacts, and document exact revisions and checksums.

Every dataset release should include:
- dataset card and intended use;
- source datasets/models and evidence for provenance;
- license and redistribution permissions;
- language and category distribution;
- filtering, deduplication, and split methodology;
- known limitations and contamination risks;
- reproducible evaluation protocol.

The repository's code license does not override the license of data stored here.
