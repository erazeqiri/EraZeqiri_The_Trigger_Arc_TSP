
import random
import math
from pathlib import Path

from parser import read_instance
from validator import is_valid_route
from cost_calculator import CostCalculator


def generate_initial_route(
    n, arcs, max_steps=100000, max_restarts=10
):
    adjacency = {node: set() for node in range(n)}

    for arc in arcs:
        adjacency[arc["from"]].add(arc["to"])

    for attempt in range(max_restarts):
        route = [0]
        visited = {0}
        steps = 0

        def backtrack():
            nonlocal steps

            if steps >= max_steps:
                return False

            steps += 1

            if len(route) == n:
                return 0 in adjacency[route[-1]]

            current = route[-1]

            neighbors = [
                node for node in adjacency[current]
                if node not in visited
            ]

            random.shuffle(neighbors)

            neighbors.sort(
                key=lambda node: len(
                    adjacency[node] - visited - {node}
                )
            )

            for node in neighbors:
                route.append(node)
                visited.add(node)

                if backtrack():
                    return True

                route.pop()
                visited.remove(node)

                if steps >= max_steps:
                    break

            return False

        if backtrack():
            return route + [0]

    return None


def generate_neighbor(
    route,
    arcs=None,
    max_attempts=100,
    existing_arcs=None
):
    if len(route) < 4:
        return route.copy()

    if existing_arcs is None and arcs is not None:
        existing_arcs = {
            (arc["from"], arc["to"])
            for arc in arcs
        }

    for _ in range(max_attempts):
        neighbor = route.copy()

        operation = random.choice([
            "swap",
            "relocate",
            "segment"
        ])

        if operation == "swap":
            i, j = random.sample(
                range(1, len(neighbor) - 1), 2
            )

            neighbor[i], neighbor[j] = (
                neighbor[j], neighbor[i]
            )

        elif operation == "relocate":
            i, j = random.sample(
                range(1, len(neighbor) - 1), 2
            )

            node = neighbor.pop(i)
            neighbor.insert(j, node)

        else:
            internal = neighbor[1:-1]

            if len(internal) < 3:
                continue

            start = random.randrange(
                0, len(internal) - 1
            )

            end = random.randrange(
                start + 2, len(internal) + 1
            )

            segment = internal[start:end]

            remaining = (
                internal[:start] + internal[end:]
            )

            insert_at = random.randrange(
                len(remaining) + 1
            )

            new_internal = (
                remaining[:insert_at]
                + segment
                + remaining[insert_at:]
            )

            neighbor = (
                [route[0]]
                + new_internal
                + [route[-1]]
            )

        if neighbor == route:
            continue

        if existing_arcs is None or all(
            (neighbor[k], neighbor[k + 1]) in existing_arcs
            for k in range(len(neighbor) - 1)
        ):
            return neighbor

    return route.copy()


def simulated_annealing(
    n,
    arcs,
    relations,
    initial_temperature=100.0,
    cooling_rate=0.995,
    max_iterations=5000,
    initial_route=None
):
    if initial_temperature <= 0:
        raise ValueError("Temperature must be positive")

    if not 0 < cooling_rate < 1:
        raise ValueError("Invalid cooling rate")

    # Warm Start
    if initial_route is not None:
        current_route = initial_route.copy()

        if not is_valid_route(current_route, n, arcs):
            raise ValueError("Invalid initial route")

    else:
        current_route = generate_initial_route(n, arcs)

    if current_route is None:
        return None, float("inf")

    calculator = CostCalculator(arcs, relations)

    # Bashkesia e harqeve krijohet vetem nje here
    existing_arcs = {
        (arc["from"], arc["to"])
        for arc in arcs
    }

    current_cost = calculator.calculate(current_route)

    if current_cost is None:
        raise ValueError("Cannot calculate initial cost")

    best_route = current_route.copy()
    best_cost = current_cost

    temperature = initial_temperature

    for iteration in range(max_iterations):

        neighbor = generate_neighbor(
            current_route,
            existing_arcs=existing_arcs
        )

        if neighbor != current_route:

            neighbor_cost = calculator.calculate(neighbor)

            if neighbor_cost is not None:

                delta = neighbor_cost - current_cost

                if delta <= 0 or random.random() < math.exp(
                    -delta / temperature
                ):
                    current_route = neighbor
                    current_cost = neighbor_cost

                    if current_cost < best_cost:
                        best_route = current_route.copy()
                        best_cost = current_cost

        temperature *= cooling_rate

        if temperature < 0.001:
            break

    if not is_valid_route(best_route, n, arcs):
        raise RuntimeError("Invalid final route")

    return best_route, best_cost


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "example.txt"

    n, m, r, arcs, relations = read_instance(file_path)

    best_route, best_cost = simulated_annealing(
        n, arcs, relations
    )

    print("Rruga me e mire:", best_route)
    print("Kostoja me e mire:", best_cost)

    if best_route is not None:
        print(
            "E vlefshme:",
            is_valid_route(best_route, n, arcs)
        )
