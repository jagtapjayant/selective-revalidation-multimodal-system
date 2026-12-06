from pathlib import Path
import pandas as pd
import streamlit as st
from src.dependency_graph import DEPENDENCIES, graph_edges, descendants
from src.test_selection import TEST_COMPONENTS, select_tests

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Selective Revalidation Demo", page_icon="🧪", layout="wide")
st.title("Selective Revalidation of Multimodal AI Systems")
st.caption("Interactive proof-of-concept • manually specified dependency graph • synthetic multimodal pipeline")

with st.expander("What this prototype demonstrates", expanded=True):
    st.write("A change in one pipeline component can affect downstream components. The demo compares full-pipeline, component-only, and dependency-aware selective test selection.")
    st.warning("This is an educational proof-of-concept. It does not automatically discover dependencies, measure execution-time savings, or establish production-scale performance.")

left, right = st.columns([1, 1])
with left:
    st.subheader("1. Select a changed component")
    component = st.selectbox("Changed component", list(DEPENDENCIES.keys()), index=list(DEPENDENCIES).index("image_preprocessing"))
    st.write("**Direct downstream components:**", ", ".join(DEPENDENCIES[component]) or "None")
    st.write("**All reachable downstream components:**", ", ".join(sorted(descendants(DEPENDENCIES, component))) or "None")
with right:
    st.subheader("2. Compare test-selection strategies")
    selections = {
        "Full pipeline": select_tests(component, "full"),
        "Component only": select_tests(component, "component_only"),
        "Selective": select_tests(component, "selective"),
    }
    comparison = pd.DataFrame([{"Strategy": name, "Tests selected": len(ids), "Test IDs": ", ".join(ids)} for name, ids in selections.items()])
    st.dataframe(comparison, use_container_width=True, hide_index=True)
    reduction = 100 * (1 - len(selections["Selective"]) / len(selections["Full pipeline"]))
    st.metric("Test-count reduction vs full pipeline", f"{reduction:.1f}%")

st.subheader("Dependency graph")
edge_df = pd.DataFrame(graph_edges(), columns=["From", "To"])
st.dataframe(edge_df, use_container_width=True, hide_index=True)

st.subheader("Recorded experimental results")
results_path = ROOT / "results" / "experimental_results.csv"
results = pd.read_csv(results_path)
st.dataframe(results, use_container_width=True, hide_index=True)
avg = results["Test Reduction (%)"].mean()
st.metric("Average recorded test-count reduction", f"{avg:.2f}%")
case = results.loc[results["Experiment"] == "Image scaling"].iloc[0]
c1, c2, c3 = st.columns(3)
c1.metric("Baseline accuracy", f"{case['Baseline Accuracy (%)']:.2f}%")
c2.metric("After image scaling", f"{case['Modified Accuracy (%)']:.2f}%")
c3.metric("Accuracy change", f"{case['Accuracy Difference (pp)']:.2f} pp")
st.caption("The CSV contains previously recorded project results. This app displays those results; it does not rerun the original model experiments.")

st.subheader("Test registry")
st.dataframe(pd.DataFrame([{"Test ID": k, "Mapped component": v} for k, v in TEST_COMPONENTS.items()]), use_container_width=True, hide_index=True)
