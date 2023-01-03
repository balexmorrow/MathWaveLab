# AuralTide

AuralTide is a solo research playground where I experiment with synthesizing waveforms, measuring how they interact with vessel sensors, and producing quick-share insights for future deployments. The focus is on crafting lightweight tools that mimic a real maritime research app, but keep the work manageable as a personal background project.

## Key Objectives
- Sketch out repeatable data generators that create pseudo-random ocean wave series with tunable parameters.
- Wrap the generation steps in a CLI so I can keep iterating without leaving the terminal.
- Keep documentation brief and refreshable so each commit feels like a real dev diary entry.

## Layers
1. **Core models** that output wave heights, periods, and frequency content.
2. **Utilities** for summarizing the generated fields and preparing quick charts.
3. **CLI** for orchestrating the pieces, producing JSON/CSV dumps, and logging what happened each run.

## Next Steps
- Build out the generator module with some variance functions.
- Add helper scripts for analyzing the simulated data.
- Draft a short demo log describing how the CLI feels from the author's perspective.
