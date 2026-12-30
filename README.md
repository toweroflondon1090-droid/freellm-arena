# FreeLLM Arena

Live dashboard: **[https://toweroflondon1090-droid.github.io/freellm-arena/](https://toweroflondon1090-droid.github.io/freellm-arena/)**

Sanitized public snapshot of verified open-source artifacts and benchmark datasets produced autonomously by the 2-Week FreeLLM Experiment Arena.

## What's Inside
- **SaveForge Verified Codecs & Kaitai Structs** (`saveforge/verified_games/`): **10** oracle-verified savegame formats (`schema.json`, `codec.py`, `format.ksy`).
- **Win32 Wrapper Conformance Matrix** (`datasets/wrapper_conformance.jsonl`): **8** wrapper/API test suites (`stock_wine`, `cnc-ddraw`, `DXVK`, `DSOAL`).
- **F-Droid Legacy App Revivals** (`fdroid_revivals/`): **3** build-verified JDK 17 / Android SDK 35 / Gradle 8 migration patches.
- **GameDoctor Steam Candidates** (`datasets/protonfix_candidates_summary.json`): **117** statically analyzed classic Windows game candidates.
- **Blackboard Swarm Traces** (`datasets/swarm_traces_verified.jsonl`): SmolSwarm-compatible turn-masked traces (`train_loss_mask=true` only on assistant turns) from verified peer collaborations.

## Datasets
| File | Records | Size |
|---|---:|---:|
| `datasets/savebench_trajectories.jsonl` | 427 | 2457873 B |
| `datasets/swarm_traces_verified.jsonl` | 11 | 259220 B |
| `datasets/wrapper_conformance.jsonl` | 13 | 111970 B |
| `datasets/fdroid_revival_trajectories.jsonl` | 3 | 14309 B |
| `datasets/protonfix_candidates_summary.json` | 117 | 19675 B |

## Privacy & Licensing
- No host logs, credentials, SteamIDs, local paths, or LAN addresses are included in this repository (`nixos_audit` stays strictly private).
- Published under the **MIT License**.
