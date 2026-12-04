
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root / "src"))

from parser import read_instance
from cost_calculator import (
    get_arc_cost,
    calculate_route_cost,
    CostCalculator,
)

file_path = project_root / "data" / "example.txt"
n, m, r, arcs, relations = read_instance(file_path)


def test_arc_cost():
    cost = get_arc_cost(arcs, 0, 2)
    assert cost == 10.0


def test_first_route():
    route = [0, 2, 1, 4, 3, 0]
    total = calculate_route_cost(route, arcs, relations)
    assert total == 71.0


def test_second_route():
    route = [0, 3, 2, 1, 4, 0]
    total = calculate_route_cost(route, arcs, relations)
    assert total == 62.0


def test_latest_trigger_wins():
    test_arcs = [
        {"id": 0, "from": 0, "to": 1, "cost": 10.0},
        {"id": 1, "from": 1, "to": 2, "cost": 10.0},
        {"id": 2, "from": 2, "to": 0, "cost": 20.0},
    ]

    test_relations = [
        {"trigger_id": 0, "target_id": 2, "new_cost": 5.0},
        {"trigger_id": 1, "target_id": 2, "new_cost": 8.0},
    ]

    calculator = CostCalculator(test_arcs, test_relations)

    assert calculator.calculate([0, 1, 2, 0]) == 28.0


def test_trigger_does_not_change_past_cost():
    test_arcs = [
        {"id": 0, "from": 0, "to": 1, "cost": 10.0},
        {"id": 1, "from": 1, "to": 2, "cost": 10.0},
        {"id": 2, "from": 2, "to": 0, "cost": 20.0},
    ]

    test_relations = [
        {"trigger_id": 1, "target_id": 0, "new_cost": 2.0},
    ]

    calculator = CostCalculator(test_arcs, test_relations)

    assert calculator.calculate([0, 1, 2, 0]) == 40.0


def test_trigger_target_not_in_route():
    test_arcs = [
        {"id": 0, "from": 0, "to": 1, "cost": 10.0},
        {"id": 1, "from": 1, "to": 2, "cost": 10.0},
        {"id": 2, "from": 2, "to": 0, "cost": 20.0},
        {"id": 3, "from": 0, "to": 2, "cost": 30.0},
    ]

    test_relations = [
        {"trigger_id": 0, "target_id": 3, "new_cost": 1.0},
    ]

    calculator = CostCalculator(test_arcs, test_relations)

    assert calculator.calculate([0, 1, 2, 0]) == 40.0


def test_invalid_arc():
    calculator = CostCalculator(arcs, relations)

    assert calculator.calculate([0, 1, 0]) is None


def test_repeated_calculations_are_independent():
    calculator = CostCalculator(arcs, relations)

    assert calculator.calculate([0, 2, 1, 4, 3, 0]) == 71.0
    assert calculator.calculate([0, 3, 2, 1, 4, 0]) == 62.0
    assert calculator.calculate([0, 2, 1, 4, 3, 0]) == 71.0
