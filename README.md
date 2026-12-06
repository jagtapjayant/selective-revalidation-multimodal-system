# Selective Revalidation of Multimodal AI Systems

A small, runnable Streamlit demonstration of dependency-aware test selection for a synthetic multimodal AI pipeline with image, text, and tabular branches.

## Important scope and reproducibility note

This repository is a **clean, self-contained demonstration reconstruction** based on the documented conference prototype design and its consolidated results. The original experiment source files were not available when this repository was assembled. Therefore:

- `results/experimental_results.csv` contains the previously recorded results from the project, not results newly reproduced by this repository.
- `experiments/consolidated_experiment_results.py` formats those recorded values into the CSV; it does not rerun the original model experiments.
- The dependency graph and test mappings are manually specified.
- The Streamlit app demonstrates graph-based selection and displays the recorded results. It is not a production testing framework.

Do not describe the repository as an independent reproduction of the original experiments until the original experiment scripts/data are restored and the results are rerun.

## Project structure

```text
selective-revalidation-multimodal-ai/
├── README.md
├── requirements.txt
├── app.py
├── src/
│   ├── __init__.py
│   ├── dependency_graph.py
│   ├── test_selection.py
│   ├── validation_tests.py
│   └── validation_engine.py
├── experiments/
│   └── consolidated_experiment_results.py
├── results/
│   └── experimental_results.csv
└── docs/
    └── architecture.png
```

## Requirements

- Python 3.10 or newer
- VS Code
- Git
- Internet connection for the initial package installation

## Run in VS Code (Windows PowerShell)

Open this folder in VS Code. Open **Terminal → New Terminal**, then run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run this once in the current terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Streamlit will print a local URL, normally `http://localhost:8501`. Open it in your browser.

## Run the results-formatting script

```powershell
python experiments/consolidated_experiment_results.py
```

This writes the previously recorded consolidated values to `results/experimental_results.csv`.

## Method

The manually specified graph contains these branches:

- `image_source → image_preprocessing → image_features`
- `text_source → text_preprocessing → text_features`
- `tabular_source → tabular_preprocessing → tabular_features`
- Each feature branch feeds `multimodal_integration → prediction`.

For a changed component, selective revalidation includes tests mapped to that component and all reachable downstream components.

### Test registry

| Test | Mapped component | Purpose |
|---|---|---|
| T01 | image_preprocessing | Image preprocessing check |
| T02 | image_features | Image feature check |
| T03 | text_preprocessing | Text preprocessing check |
| T04 | text_features | Text feature check |
| T05 | tabular_preprocessing | Tabular preprocessing check |
| T06 | tabular_features | Tabular feature check |
| T07 | multimodal_integration | Multimodal integration check |
| T08 | prediction | Prediction regression check |
| T09 | text_features | Text feature-change check |
| T10 | tabular_features | Tabular feature-change check |

## Recorded results

The previously consolidated results report a 55% average **test-count reduction** across four controlled scenarios. This is not a measured runtime or computational-cost reduction.

The image-scaling scenario reduced image intensity to 10% of its original value. Recorded accuracy changed from 93.33% to 50.00% (a 43.33 percentage-point decrease). Text and biomarker suppression triggered feature-change checks, but did not reduce accuracy on the recorded test split. Image inversion was a benign transformation in that evaluation.

The reported detection statement should be phrased precisely: **selective revalidation detected all three injected pipeline changes, including one that caused a substantial downstream prediction regression.** Do not call all three predictive regressions.

## Limitations

- Synthetic dataset and small evaluation (120 records; 30 test records).
- One model configuration and one train/test split in the recorded experiment.
- Four controlled change scenarios and ten manually registered tests.
- Manually specified dependency graph and test-to-component mappings.
- No automatic dependency discovery, CI/CD integration, production deployment, runtime benchmarking, or scalability evaluation.
- Feature-change checks are paired comparisons, not general-purpose distribution-shift detectors.

## GitHub upload from VS Code

1. Create a new **public** GitHub repository named `selective-revalidation-multimodal-ai` (do not initialize it with a README if you already have this local README).
2. In VS Code, open this project folder.
3. Open Source Control, initialize the repository if prompted, and stage the project files.
4. Commit with message `Initial conference demonstration project`.
5. Select **Publish Branch** / **Publish to GitHub**, sign in, and choose the repository you created.
6. Before publishing, ensure `.venv/`, `__pycache__/`, and local machine-specific files are not included. Add a `.gitignore` if needed.

## Citation / presentation use

When presenting, identify this as an experimental proof-of-concept. Keep the limitations visible and distinguish test-count reduction from runtime savings.
