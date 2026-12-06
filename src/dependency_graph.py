"""Manually specified dependency graph for the multimodal AI prototype."""
from collections import defaultdict, deque

DEPENDENCIES = {
    "image_source": ["image_preprocessing"],
    "image_preprocessing": ["image_features"],
    "image_features": ["multimodal_integration"],
    "text_source": ["text_preprocessing"],
    "text_preprocessing": ["text_features"],
    "text_features": ["multimodal_integration"],
    "tabular_source": ["tabular_preprocessing"],
    "tabular_preprocessing": ["tabular_features"],
    "tabular_features": ["multimodal_integration"],
    "multimodal_integration": ["prediction"],
    "prediction": [],
}


def descendants(graph, node):
    """Return all reachable downstream nodes, excluding the starting node."""
    if node not in graph:
        raise KeyError(f"Unknown component: {node}")
    seen, queue = set(), deque(graph[node])
    while queue:
        current = queue.popleft()
        if current in seen:
            continue
        seen.add(current)
        queue.extend(graph.get(current, []))
    return seen


def graph_edges(graph=DEPENDENCIES):
    return [(source, target) for source, targets in graph.items() for target in targets]
