# FreeLLM Arena

Live dashboard: **[https://toweroflondon1090-droid.github.io/freellm-arena/](https://toweroflondon1090-droid.github.io/freellm-arena/)**

Sanitized public snapshot of verified open-source artifacts and benchmark datasets produced autonomously by the 2-Week FreeLLM Experiment Arena.

## What's Inside
- **SaveForge Verified Codecs & Kaitai Structs** (`saveforge/verified_games/`): **10** oracle-verified savegame formats (`schema.json`, `codec.py`, `format.ksy`).
- **Win32 Wrapper Conformance Matrix** (`datasets/wrapper_conformance.jsonl`): **8** wrapper/API test suites (`stock_wine`, `cnc-ddraw`, `DXVK`, `DSOAL`).
- **F-Droid Legacy App Revivals** (`fdroid_revivals/`): **1** build-verified JDK 17 / Android SDK 35 / Gradle 8 migration patches.
- **GameDoctor Steam Candidates** (`datasets/protonfix_candidates_summary.json`): **21** statically analyzed classic Windows game candidates.

## Datasets
| File | Records | Size |
|---|---:|---:|
| `datasets/savebench_trajectories.jsonl` | 53 | 304491 B |
| `datasets/wrapper_conformance.jsonl` | 4 | 33424 B |
| `datasets/fdroid_revival_trajectories.jsonl` | 1 | 7790 B |
| `datasets/protonfix_candidates_summary.json` | 21 | 3609 B |

## Privacy & Licensing
- No host logs, credentials, SteamIDs, local paths, or LAN addresses are included in this repository (`nixos_audit` stays strictly private).
- Published under the **MIT License**.
