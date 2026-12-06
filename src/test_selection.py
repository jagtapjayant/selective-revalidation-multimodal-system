"""Three test-selection strategies used in the demonstration."""
from .dependency_graph import descendants

TEST_COMPONENTS = {
    "T01": "image_preprocessing",
    "T02": "image_features",
    "T03": "text_preprocessing",
    "T04": "text_features",
    "T05": "tabular_preprocessing",
    "T06": "tabular_features",
    "T07": "multimodal_integration",
    "T08": "prediction",
    "T09": "text_features",
    "T10": "tabular_features",
}


def select_tests(changed_component, strategy="selective", graph=None):
    """Return test IDs for full, component-only, or selective revalidation."""
    from .dependency_graph import DEPENDENCIES
    graph = graph or DEPENDENCIES
    if strategy == "full":
        return list(TEST_COMPONENTS)
    if changed_component not in graph:
        raise KeyError(f"Unknown component: {changed_component}")
    if strategy == "component_only":
        affected = {changed_component}
    elif strategy == "selective":
        affected = {changed_component} | descendants(graph, changed_component)
    else:
        raise ValueError("strategy must be full, component_only, or selective")
    return [test_id for test_id, component in TEST_COMPONENTS.items() if component in affected]
