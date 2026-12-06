"""Write the consolidated results recorded for the conference prototype.

These values are transcribed from the project's previously reviewed experiment output.
This script formats the recorded results; it does not rerun the original experiments.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTS = [
    {"Experiment":"Image inversion","Dataset Records":120,"Test Records":30,"Prediction Agreement (%)":96.67,"Baseline Accuracy (%)":93.33,"Modified Accuracy (%)":96.67,"Accuracy Difference (pp)":3.33,"Full Tests":10,"Full Failures":0,"Component Tests":1,"Component Failures":0,"Selective Tests":4,"Selective Failures":0,"Test Reduction (%)":60.00},
    {"Experiment":"Image scaling","Dataset Records":120,"Test Records":30,"Prediction Agreement (%)":50.00,"Baseline Accuracy (%)":93.33,"Modified Accuracy (%)":50.00,"Accuracy Difference (pp)":-43.33,"Full Tests":10,"Full Failures":1,"Component Tests":1,"Component Failures":0,"Selective Tests":4,"Selective Failures":1,"Test Reduction (%)":60.00},
    {"Experiment":"Text","Dataset Records":120,"Test Records":30,"Prediction Agreement (%)":100.00,"Baseline Accuracy (%)":93.33,"Modified Accuracy (%)":93.33,"Accuracy Difference (pp)":0.00,"Full Tests":10,"Full Failures":1,"Component Tests":1,"Component Failures":0,"Selective Tests":5,"Selective Failures":1,"Test Reduction (%)":50.00},
    {"Experiment":"Tabular","Dataset Records":120,"Test Records":30,"Prediction Agreement (%)":100.00,"Baseline Accuracy (%)":93.33,"Modified Accuracy (%)":93.33,"Accuracy Difference (pp)":0.00,"Full Tests":10,"Full Failures":1,"Component Tests":1,"Component Failures":0,"Selective Tests":5,"Selective Failures":1,"Test Reduction (%)":50.00},
]

if __name__ == "__main__":
    df = pd.DataFrame(RESULTS)
    out = ROOT / "results" / "experimental_results.csv"
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print(df.to_string(index=False))
    print(f"\nAverage selective test-count reduction: {df['Test Reduction (%)'].mean():.2f}%")
    print(f"Saved: {out}")
