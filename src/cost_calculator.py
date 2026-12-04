
from pathlib import Path
from parser import read_instance


def get_arc_cost(arcs, from_node, to_node):
    for arc in arcs:
        if arc["from"] == from_node and arc["to"] == to_node:
            return arc["cost"]

    return None


class CostCalculator:

    def __init__(self, arcs, relations):
        self.arc_lookup = {}
        self.trigger_lookup = {}

        for arc in arcs:
            key = (arc["from"], arc["to"])
            self.arc_lookup.setdefault(key, arc)

        for relation in relations:
            trigger_id = relation["trigger_id"]
            target_id = relation["target_id"]
            new_cost = relation["new_cost"]

            self.trigger_lookup.setdefault(
                trigger_id, {}
            )[target_id] = new_cost

    def calculate(self, route):
        route_arcs = []

        # Identifikimi i harqeve te rruges
        for i in range(len(route) - 1):
            current_arc = self.arc_lookup.get(
                (route[i], route[i + 1])
            )

            if current_arc is None:
                return None

            route_arcs.append(current_arc)

        route_arc_ids = {
            arc["id"] for arc in route_arcs
        }

        total_cost = 0
        active_costs = {}

        for current_arc in route_arcs:
            arc_id = current_arc["id"]

            cost = active_costs.get(
                arc_id, current_arc["cost"]
            )

            total_cost += cost

            updates = self.trigger_lookup.get(arc_id)

            if not updates:
                continue

            # Perpunimi vetem i relacioneve relevante
            if len(updates) <= len(route_arc_ids):

                for target_id, new_cost in updates.items():
                    if target_id in route_arc_ids:
                        active_costs[target_id] = new_cost

            else:

                for target_id in route_arc_ids:
                    if target_id in updates:
                        active_costs[target_id] = updates[target_id]

        return total_cost


def calculate_route_cost(route, arcs, relations):
    calculator = CostCalculator(arcs, relations)
    return calculator.calculate(route)


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "example.txt"

    n, m, r, arcs, relations = read_instance(file_path)

    cost = get_arc_cost(arcs, 0, 2)
    print("Kostoja e harkut 0 -> 2:", cost)

    route = [0, 3, 2, 1, 4, 0]

    total = calculate_route_cost(route, arcs, relations)

    print("Rruga:", route)
    print("Kostoja totale:", total)
