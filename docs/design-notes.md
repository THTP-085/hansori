# Design notes

Korean speech datasets often mix Hangul, Latin acronyms, compatibility jamo, and subtitle punctuation. Hansori keeps normalization explicit and reversible enough for audit logs.

TODO: revisit perf for very large JSONL manifests.

- Incremental note 102: kept behavior stable while tightening boundaries.
