# The Science of Networking
## A Marketer’s Introduction to Graph Theory
**Joe Domaleski · Marketing Data Science**  
https://blog.marketingdatascience.ai

A complete teaching notebook, synthetic data and article figures. No article draft is included: inspect the results in Colab first.

## Run in Google Colab
1. Visit https://colab.research.google.com and select **Upload**.
2. Upload `science_of_networking.ipynb`.
3. Select a CPU runtime and **Runtime → Run all**. No credentials or Drive mount needed.
4. If package installation requests a restart, restart and run all again.
5. Confirm the final **All checks passed** message. Review all tables and figures.
6. Set `DOWNLOAD_OUTPUTS = True` in the optional download cell and run that cell to retrieve figures and CSVs.

Internet access is required for the initial package installation. Runtime varies; allow several minutes. The notebook is self-contained and requires no repository files to run. Colab itself has not been tested by the authoring environment; see VERIFICATION.md for actual checks performed.

## Local run and verification
Python 3.10–3.12 is the intended baseline; exact tested version is in the execution manifest.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python verify.py
```

`verify.py` runs every cell in a fresh kernel, including dependency installation, asserts consistency, and saves the executed notebook. On Windows use `.venv\Scripts\activate` instead. The notebook also supports interactive Jupyter execution using your preferred Jupyter frontend.

## Contents
- `science_of_networking.ipynb`: self-contained notebook with saved outputs.
- `requirements.txt`: pinned analysis dependencies.
- `requirements-dev.txt`, `verify.py`: execution/validation tools.
- `networking_outputs/figures/`: seven figures, each in 300-dpi PNG, SVG and PDF.
- `networking_outputs/data/`: person and edge tables, centralities, layouts, 900 main strategy rows, 600 sensitivity rows, paired differences and summaries.
- `networking_outputs/manifest.json`: seeds, versions, assumptions and rejection counts.
- `networking_outputs/FIGURES.md`: captions and alt text.
- `networking_outputs/computed_findings.txt`: computed means for editorial review.
- `VERIFICATION.md`: checks actually performed and remaining Colab verification.

## Experiment in brief
50 people, five primary circles of ten, overlapping secondary affiliations; 300 accepted networks, three interventions adding exactly five edges to the same baseline. Compare within-circle contacts, across-circle contacts and introductions among existing contacts. Two 100-network sensitivity scenarios vary cross-affiliation edge probability. All distributions are descriptive. Accepted graphs must be connected and have at least one person eligible for all strategies; rejection is reported. The notebook explains each metric and the conditioning in detail.

Do not equate edge counts with effort, centrality with influence, or structural changes with causal sales improvements. Weak ties, cross-circle edges and graph-theoretic bridges are distinct. Referral data are synthetic counts, not conversion or revenue. There is no guaranteed winning strategy.

## Publish on GitHub
Create a repository named `science-of-networking` and upload the contents of this folder, preserving subdirectories. No remote repository has been created. After publishing, open the notebook through Colab's GitHub tab using your repository URL. A badge is deliberately omitted until the actual owner and URL are known.

Review attribution and choose an appropriate code/content license before public distribution; no license has been selected on your behalf. The included data are entirely fictional. Do not add real contact data to a public repository.
