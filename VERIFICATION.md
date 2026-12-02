# Verification report

## Notebook execution
Executed all 13 code cells in a fresh local Jupyter kernel with Python 3.12.1, NumPy 1.26.4, pandas 2.2.3, NetworkX 3.4.2 and Matplotlib 3.9.4. The installation cell was included. All notebook assertions passed, outputs are saved, and no cell contains an error output. The notebook schema was validated after execution. Explanatory prose was subsequently clarified to identify the unchanged introduction-strategy reach and closeness as mathematical identities.

## Simulation checks
- 300 main baseline networks accepted from 407 attempts; 107 disconnected draws rejected.
- 100 sparse sensitivity baselines accepted from 166 attempts; 66 disconnected draws rejected.
- 100 denser sensitivity baselines accepted from 107 attempts; seven disconnected draws rejected.
- No connected draw was rejected for lack of an eligible focal person in these runs.
- 1,500 strategy outcomes across 500 accepted networks, each adding exactly five distinct previously absent edges.
- Assertions verify shared baselines, focal degree and network density identities, nonincreasing mean paths, nondecreasing reach and the fixed-removal resilience measure.
- Repeated generation of the demonstration graph and repeated execution of the first two simulation blocks match exactly.
- Known three-node path checks validate expected betweenness, closeness and effective-size values.
- Directed referral totals reconcile between sending and receiving counts.

## Figure and bundle checks
Seven figures exported in PNG, SVG and PDF (21 files). All seven PNGs visually reviewed in a contact sheet for layout, legends, labels and clipping. Captions and alt text accompany the figures. Notebook and ZIP contents validated; checksums supplied for repository files.

## Limitations of verification
Google Colab has not been run here. Upload the notebook and Run all in Colab before drafting the article. Local font-cache warnings and a restricted process-inspection warning appeared in the execution log; they did not cause cell errors or prevent exports. Numerical reproducibility is targeted for the pinned environment; image bytes and layout details may vary across platforms or dependency versions. Checks validate consistency, not the social model or external validity. Dependency pins are an execution baseline, not a security audit. See the notebook for selection effects and model limitations.
