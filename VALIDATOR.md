# Gate limits

The dependency-free validator enforces the small JSON Schema keyword subset used in the starter schemas, local SHA-256 integrity, references and review declarations. It is not a general JSON Schema implementation, external provenance validator, signature verifier or scientific referee. Claim review hashes bind the claim (excluding `review_refs`) and the referenced evidence records using sorted compact UTF-8 Python JSON; this is a versioned local convention, not RFC 8785. Future gates should verify actual human PR approval, pinned source availability, artifact provenance and experiment execution.

## Central regression gate

Run `python3 -B tools/run_tests.py` from research-core. Tests create temporary synthetic topic fixtures and use the canonical schemas directly; no research results or actual human review are asserted. The validator rejects empty claim sets. Negative controls cover unknown evidence, missing review, altered claim or evidence, invalid status, unknown fields, duplicate keys and artifact path escape. The workflow tests the core validator; it does not yet verify or propagate copies in topic repositories. This stricter acceptance rule must be adopted by separate reviewed PRs before it applies there.

## CIR-CORE-FIX-001

CI rejects empty and entirely skipped suites. It also runs the [18 targeted
mutations](evidence/README.md) against isolated copies. Review these edits
when changing the validator. A missing or ambiguous target fails the run.
