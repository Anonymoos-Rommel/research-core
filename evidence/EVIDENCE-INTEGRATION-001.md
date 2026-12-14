| CIR-05 | https://github.com/CentralInfraResearch/agentic-engineering/pull/10 | `c4f4a8bd53fc1f62f2465cb72731fc90b98dd002` | `cc8e9f1edbaea9bdde2174926a79e92ff52225de` | [FAIL #49255690866](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49255690866): artifact readback returned zero items; cause UNKNOWN |

**State:** review package prepared; no merge. All five topic claims remain proposed.

## Topic packages

| Topic | Draft PR | Base SHA | Head SHA | CI |
|---|---|---|---|---|
| CIR-01 | https://github.com/CentralInfraResearch/merkle-ci/pull/10 | 0746e887d9a2bc8349a2b4b536c6ac185ae1b450 | a29a73f8d24faba06807cffc856867032e310f5e | FAIL: snapshot readback invalid record kind |
| CIR-02 | https://github.com/CentralInfraResearch/semantic-primitives/pull/7 | 693e18edf4517191c1c427a3a12b03068092e3ae | 7664e91f18e189e4cabd73b8f4d065c7a45b55c1 | FAIL: snapshot readback invalid record kind |
| CIR-03 | https://github.com/CentralInfraResearch/semantic-state/pull/7 | 71ac520492803227513ae5114d2d26ebb64cdc4e | db364eeef5727fcce567e78d9f96076f86284a02 | FAIL: snapshot readback invalid record kind |
| CIR-04 | https://github.com/CentralInfraResearch/verifiable-state-transitions/pull/7 | 58a0c4ab2c3df25337b948617d170ac5fde2d906 | 823d20a517a4c5b49fb4ccae665fb4b779206ee5 | FAIL: snapshot readback invalid record kind |
| CIR-05 | https://github.com/CentralInfraResearch/agentic-engineering/pull/10 | c4f4a8bd53fc1f62f2465cb72731fc90b98dd002 | 0b91e1a4f56dcc6ade866f6b887f8a1c0b76399f | FAIL: uploaded artifact ID not found on readback |

Each package adds one schema-conforming evidence envelope and digest-bound dossier artifact, updates the claim's evidence reference without changing status, edits both manuscript languages, and adds a draft next-study protocol. The envelope digest covers the dossier file bytes only; it is not the raw source-artifact digest. Unknown raw digests remain explicitly UNKNOWN.

## Existing schema assessment

The current evidence schema can represent the basic envelope (ID, description, artifact path and SHA-256, source repository/commit, kind), and the claim schema can carry evidence references. The current schemas do not type claim–evidence relations or structured scope, measurement unit, evidence family, original purpose, trust assumptions, or limitations. The topic dossiers therefore retain this interpretation alongside the existing record instead of changing the shared schema or claiming the flat reference itself proves support. A schema revision may be considered later, but it is not part of this package.

## 31-row / 24-node reconciliation

The historical report contains 31 evidence-matrix rows; its original graph listed 24 source nodes. These counts used different units and did leave source items without explicit graph nodes. The revised graph adds 11 pinned or explicitly partially pinned source nodes, for 35 nodes, and a crosswalk maps all 31 report rows to source IDs. Several rows bundle multiple files/runs; some source nodes occur in multiple rows. The number of graph nodes is not a count of independent studies. The previous report's 24-node graph has not been overwritten; this package carries the expanded, row-reconciled graph.

## CI blocker

Four topic runs reach snapshot readback and fail with invalid record kind. In the pinned P1 builder (research-core commit 5e9d787183be08386d1c8386f83b164577222aa0), the record category is derived with kind[:-1]; for the evidence folder this yields evidenc, which the snapshot verifier rejects. The CIR-05 run has a distinct transport/service symptom: upload succeeded, while same-run download reported zero artifacts for the returned ID. Its cause is UNKNOWN. No implementation change was made under the task's no-implementation constraint. The topic PRs are consequently draft and not merge-ready.

## Research boundaries

- Historical observations remain retrospective; no claim was preregistered retroactively.
- No experiment, remeasurement, Click run, claim promotion, implementation change, P3 work, or Factory activation occurred.
- CIR-05's existing 84-root index supports a bounded descriptive account only. The causal/efficiency claim still needs prospective matched work; provider token state remains UNKNOWN.
- The minimum future studies in the five topic protocol drafts are not approved or executed; sample sizes and thresholds remain unfrozen.
- Historical source-artifact digests were not recomputed in this package. Immutable Git commits pin sources; missing raw SHA-256 values are UNKNOWN.

## Evidence de-duplication

- CIR-01 paired JSON files overlap on the same 113 commit pairs; the corrected and legacy mutation sets are not fully paired.
- CIR-02 PR corrections, corpus findings and seeded defects are separate evidence roles but not independent semantic denominators.
- CIR-03 two mutation runs use one 355-mutant population; 28 non-viable mutants are not part of the 327 viable denominator.
- CIR-04 CI log, artifact, checksum list and baseline files belong to one acceptance family; separate verifier processes do not create independent implementations.
- CIR-05 retries, child follow-ups and attempts remain grouped under root job families; 84 roots are a dated index, not the lifetime task population.

The linked graph contains the 31-row crosswalk and 35 source records. The five topic PRs contain the detailed dossiers and bilingual manuscript updates. This package is a scientific integration proposal, not scientific acceptance.
