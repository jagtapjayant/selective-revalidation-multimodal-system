"""Executes selected callable checks and returns a compact report."""
from dataclasses import dataclass
from typing import Callable, Dict, Any

@dataclass
class TestResult:
    test_id: str
    passed: bool
    detail: str


def execute_tests(selected_ids, test_registry: Dict[str, Callable[[], Any]]):
    results = []
    for test_id in selected_ids:
        if test_id not in test_registry:
            results.append(TestResult(test_id, False, "No validator registered"))
            continue
        try:
            outcome = test_registry[test_id]()
            passed = bool(outcome)
            results.append(TestResult(test_id, passed, "Passed" if passed else "Validation condition not met"))
        except Exception as exc:  # demo runner reports errors instead of stopping the suite
            results.append(TestResult(test_id, False, f"Error: {type(exc).__name__}: {exc}"))
    return results
