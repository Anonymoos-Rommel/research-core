# EVIDENCE-INTEGRATION-001 — cross-repository package

**State:** review package prepared; no merge. All five topic claims remain proposed.

## Topic packages

| Topic | Draft PR | Base SHA | Head SHA | CI |
|---|---|---|---|---|
| CIR-01 | https://github.com/CentralInfraResearch/merkle-ci/pull/10 | `0746e887d9a2bc8349a2b4b536c6ac185ae1b450` | `c6b800806d94475eeb361851a5b97f387e61edda` | [PASS #49271057125](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49271057125) |
| CIR-02 | https://github.com/CentralInfraResearch/semantic-primitives/pull/7 | `693e18edf4517191c1c427a3a12b03068092e3ae` | `698245c7c9c7ffa2110b028fe33f1bdd436be0ad` | [PASS #49271254195](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49271254195) |
| CIR-03 | https://github.com/CentralInfraResearch/semantic-state/pull/7 | `71ac520492803227513ae5114d2d26ebb64cdc4e` | `b67c1336512e730766f8c5f871881188dd91e270` | [PASS #49271051308](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49271051308) |
| CIR-04 | https://github.com/CentralInfraResearch/verifiable-state-transitions/pull/7 | `58a0c4ab2c3df25337b948617d170ac5fde2d906` | `cc3396d7268e06a96e008d0797c6aa60dc767b3b` | [PASS #49271048464](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49271048464) |
| CIR-05 | https://github.com/CentralInfraResearch/agentic-engineering/pull/10 | `c4f4a8bd53fc1f62f2465cb72731fc90b98dd002` | `988139f9c01ca13c54226d63121a4c2bcc02cc31` | [PASS #49271057983](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49271057983) |

Each package adds one schema-conforming evidence envelope and digest-bound dossier artifact, updates the claim's evidence reference without changing status, edits both manuscript languages, and adds a draft next-study protocol. The envelope digest covers the dossier file bytes only; it is not the raw source-artifact digest. Unknown raw digests remain explicitly UNKNOWN.

## Existing schema assessment

The current evidence schema can represent the basic envelope (ID, description, artifact path and SHA-256, source repository/commit, kind), and the claim schema can carry evidence references. The current schemas do not type claim–evidence relations or structured scope, measurement unit, evidence family, original purpose, trust assumptions, or limitations. The topic dossiers therefore retain this interpretation alongside the existing record instead of changing the shared schema or claiming the flat reference itself proves support. A schema revision may be considered later, but it is not part of this package.

## 31-row / 24-node reconciliation

The historical report contains 31 evidence-matrix rows; its original graph listed 24 source nodes. These counts used different units and did leave source items without explicit graph nodes. The revised graph adds 11 pinned or explicitly partially pinned source nodes, for 35 nodes, and a crosswalk maps all 31 report rows to source IDs. Several rows bundle multiple files/runs; some source nodes occur in multiple rows. The number of graph nodes is not a count of independent studies. The previous report's 24-node graph has not been overwritten; this package carries the expanded, row-reconciled graph.

## RESEARCH-INFRA-REMEDIATION-001

### Shared snapshot builder
The pinned builder at the original Core revision derived record kinds with `kind[:-1]`; the directory name `evidence` therefore became the unsupported kind `evidenc`. Research Core PR #11 fixes this with an explicit directory-to-kind mapping, a reverse verifier mapping, shared status contracts, and rejection of unknown validated-index fields. The fix is at HEAD `9d24cf7cccf3e511d2c03898ed32008d59b44ad8`; CI [#49270515060](https://github.com/CentralInfraResearch/research-core/actions/runs/49270515060) passed 52 tests and 18/18 targeted mutations. The first run exposed a malformed test fixture missing the evidence artifact path; that fixture was corrected and the successful CI uses the corrected HEAD.

The topic workflows pin this exact proposed Core revision and run its tests in a dedicated virtual environment with the pinned `mcp==2.3.0` dependency. An initial direct install was invisible to Python isolated mode (`-I`) and correctly failed with `ModuleNotFoundError`; using the venv interpreter preserved isolated execution and the full test suite.

### CIR-05 readback and evidence digest
Two failures were distinct. Run [#49254174068](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49254174068) on older HEAD `0b91e1a4f56dcc6ade866f6b887f8a1c0b76399f` uploaded artifact `16733798714`; the immediate same-run download reported zero artifacts, while a later Actions API query listed the same artifact under that run and HEAD. The root cause remains UNKNOWN. No retry or gate relaxation was added.

Run [#49255690866](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49255690866) on HEAD `cc8e9f1edbaea9bdde2174926a79e92ff52225de` failed earlier at `CIR-05-E001: digest mismatch`; snapshot creation, upload and readback were skipped. The exact dossier blob bytes were hashed and the evidence envelope digest was corrected to `1db2bae2fd5583d03bd30d91cb528981a1ae0c194462116f0031703445768bc4`, without changing dossier contents. CIR-02 had the same envelope/artifact digest mismatch; its exact blob bytes were recomputed as `b2df516633902fb077025692e17fd9c3595382d1fceeca95be7417c7f4f04fb0` and recorded. Both topics now pass their unchanged digest validation.

### Integrated snapshot acceptance
All five current topic PR workflows passed the pinned Core regressions, topic validation, deterministic snapshot creation, same-run artifact readback and exact revision verification. Claim statuses remain proposed; each run reports one claim and one evidence record, with no review records. Current snapshot details:

| Topic | Topic HEAD | CI run | Artifact ID | Artifact ZIP SHA-256 | Snapshot SHA-256 |
|---|---|---:|---:|---|---|
| CIR-01 | `c6b800806d94475eeb361851a5b97f387e61edda` | [49271057125](https://github.com/CentralInfraResearch/merkle-ci/actions/runs/49271057125) | `16742073320` | `6d9e2b75338a8ae9d8a16b0880364db220307886bf725d2f159e02f675cc34df` | `12d85ee9afcb9ce18b96c55b5ea0f6fb3af3f7243bec4170461e331baa135208` |
| CIR-02 | `698245c7c9c7ffa2110b028fe33f1bdd436be0ad` | [49271254195](https://github.com/CentralInfraResearch/semantic-primitives/actions/runs/49271254195) | `16742738319` | `5809b1467ad4402edacccbea30a6da743e0457e6e4907fe8455f54ccc6793469` | `1b29ec089a9ab6093ac11dc3cddb799c69f69511b8c9a69642b8c687a0016f8e` |
| CIR-03 | `b67c1336512e730766f8c5f871881188dd91e270` | [49271051308](https://github.com/CentralInfraResearch/semantic-state/actions/runs/49271051308) | `16741299942` | `96b6b08b7d2af8f2d2338079b7fab53c3a3f9a17df6f7809fd49df3dd64d2f3e` | `9b537a8329c933f43e0bf17b72ded3ee3adf43f576a591fa3ed6e0900e97601` |
| CIR-04 | `cc3396d7268e06a96e008d0797c6aa60dc767b3b` | [49271048464](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49271048464) | `16742626430` | `07c7a43b304a23f23a7c8a28d36cbd033123e60b4473021cb2beef828b84c336` | `71de88df6a654468b3fed0886648155a15b2a5dffcce13ca42736b5593304882` |
| CIR-05 | `988139f9c01ca13c54226d63121a4c2bcc02cc31` | [49271057983](https://github.com/CentralInfraResearch/agentic-engineering/actions/runs/49271057983) | `16743235017` | `348635059f8ad979a364eabf4174417c6fcc019d74122fae79ca83dd40a98ca2` | `ead160413158cbb1dae068674e03175a783ff6cbb8a01e70ddbd8932c9d67345` |

The previous malformed intermediate cross-summary commit is not present in the current branch tree: the corrected file was rebuilt from the prior full content, and this update replaces only the five topic rows and blocker section. The 35 evidence records and 31 crosswalk rows remain in the existing graph; no graph node or scientific claim was changed in this remediation.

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
