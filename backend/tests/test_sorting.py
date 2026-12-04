import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import algs
from app import app


def test_shell_sort_steps_sorts_array_without_mutating_input():
    values = [5, 3, 8, 1, 9, 2, 7, 4, 6]
    original = values.copy()

    result = algs.shell_sort_steps(values)

    assert result["steps"][-1]["current_state"] == sorted(original)
    assert values == original


def test_shell_sort_steps_handles_empty_and_single_element_arrays():
    empty = algs.shell_sort_steps([])
    single = algs.shell_sort_steps([42])

    assert empty["steps"] == []
    assert single["steps"] == []


def test_shell_sort_steps_records_valid_compare_and_swap_steps():
    result = algs.shell_sort_steps([3, 1, 2])

    assert result["steps"]
    assert all(step["type"] in {"compare", "swap"} for step in result["steps"])
    assert all(len(step["indices"]) == 2 for step in result["steps"])
    assert all(
        0 <= index < 3
        for step in result["steps"]
        for index in step["indices"]
    )
    assert result["steps"][-1]["current_state"] == [1, 2, 3]


def test_shell_sort_steps_sorts_duplicate_values():
    values = [4, 2, 4, 1, 2, 4, 0]

    result = algs.shell_sort_steps(values)

    assert result["steps"][-1]["current_state"] == sorted(values)


def test_sort_endpoint_accepts_shell_algorithm():
    values = [9, 4, 7, 1, 3, 8, 2, 6, 5]
    client = app.test_client()

    response = client.post("/sort", json={"algorithm": "shell", "array": values})

    assert response.status_code == 200
    data = response.get_json()
    assert data["steps"][-1]["current_state"] == sorted(values)
    assert isinstance(data["execution_time"], (int, float))


def test_sorting_page_offers_shell_sort_for_both_sides():
    client = app.test_client()

    response = client.get("/sorting.html")

    assert response.status_code == 200
    assert response.data.count(b'value="shell"') == 2
    assert b"Shell Sort" in response.data


def test_algorithm_data_includes_shell_sort():
    client = app.test_client()

    response = client.get("/js/algorithmData.js")

    assert response.status_code == 200
    assert b"shell: {" in response.data
    assert b"Shell Sort" in response.data
