
import ast
import csv
import random
import time
from pathlib import Path

from parser import read_instance
from validator import is_valid_route
from cost_calculator import CostCalculator
from simulated_annealing import simulated_annealing


PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_ROOT / "results" / "best_55_trigger_guided.csv"
)

PILOT_FILE = (
    PROJECT_ROOT / "results" / "warm_start_improvements.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "results" / "warm_start_55_results.csv"
)

SEEDS = [42, 123, 2026]
ITERATIONS = 20000
TEMPERATURE = 2.0
COOLING_RATE = 0.9997

FIELDS = [
    "Instance",
    "PreviousCost",
    "Cost",
    "Improvement",
    "ImprovementPercent",
    "BestSeed",
    "Runtime",
    "Valid",
    "Route",
]


def read_csv(path):
    with path.open(
        newline="", encoding="utf-8-sig"
    ) as file:
        return list(csv.DictReader(file))


def main():
    paths = {
        p.name: p
        for p in (
            PROJECT_ROOT / "data" / "instances"
        ).rglob("*.txt")
    }

    baseline = read_csv(INPUT_FILE)

    if len(baseline) != 55:
        raise ValueError("Expected 55 instances")

    baseline_names = {
        row["Instance"] for row in baseline
    }

    if len(baseline_names) != 55:
        raise ValueError("Duplicate instances")

    pilot = {
        row["Instance"]: row
        for row in read_csv(PILOT_FILE)
    }

    completed = {}

    # Vazhdimi nga rezultatet e ruajtura
    if OUTPUT_FILE.exists():
        completed = {
            row["Instance"]: row
            for row in read_csv(OUTPUT_FILE)
        }

    if not set(completed).issubset(baseline_names):
        raise ValueError("Unexpected saved instance")

    print("Total instances:", len(baseline))
    print("Already completed:", len(completed))
    print("Seeds:", SEEDS)
    print("Iterations per seed:", ITERATIONS)

    batch_start = time.perf_counter()

    for index, row in enumerate(baseline, 1):
        name = row["Instance"]

        if name in completed:
            print(f"[{index}/55] {name}: Already saved")
            continue

        n, m, r, arcs, relations = read_instance(
            paths[name]
        )

        calculator = CostCalculator(arcs, relations)

        original_route = ast.literal_eval(row["Route"])
        original_cost = calculator.calculate(original_route)

        assert is_valid_route(original_route, n, arcs)
        assert abs(original_cost - float(row["Cost"])) < 1e-5

        best_route = original_route.copy()
        best_cost = original_cost
        best_seed = row.get("BestSeed", "Previous")

        start = time.perf_counter()

        print(
            f"\n[{index}/55] {name} "
            f"| Starting cost: {original_cost:.4f}",
            flush=True
        )

        # Ruajme rezultatin e pilotit nese ekziston
        if name in pilot:
            pilot_route = ast.literal_eval(
                pilot[name]["Route"]
            )

            pilot_cost = calculator.calculate(pilot_route)

            assert is_valid_route(pilot_route, n, arcs)
            assert abs(
                pilot_cost - float(pilot[name]["NewCost"])
            ) < 1e-5

            if pilot_cost < best_cost:
                best_route = pilot_route.copy()
                best_cost = pilot_cost
                best_seed = "Pilot-" + pilot[name]["Seed"]

        # Nisim nga rruga me e mire e disponueshme
        initial_route = best_route.copy()

        for seed in SEEDS:
            random.seed(seed)

            seed_start = time.perf_counter()

            candidate, cost = simulated_annealing(
                n,
                arcs,
                relations,
                initial_temperature=TEMPERATURE,
                cooling_rate=COOLING_RATE,
                max_iterations=ITERATIONS,
                initial_route=initial_route
            )

            assert is_valid_route(candidate, n, arcs)
            assert abs(
                calculator.calculate(candidate) - cost
            ) < 1e-5

            elapsed = time.perf_counter() - seed_start

            print(
                f"  Seed {seed}: "
                f"Cost={cost:.4f}, "
                f"Time={elapsed:.2f}s",
                flush=True
            )

            if cost < best_cost - 1e-9:
                best_route = candidate.copy()
                best_cost = cost
                best_seed = f"WarmStart-{seed}"

        improvement = original_cost - best_cost

        percentage = (
            improvement / original_cost * 100
            if original_cost != 0 else 0
        )

        runtime = time.perf_counter() - start

        assert is_valid_route(best_route, n, arcs)
        assert best_cost <= original_cost + 1e-9

        result = {
            "Instance": name,
            "PreviousCost": f"{original_cost:.10f}",
            "Cost": f"{best_cost:.10f}",
            "Improvement": f"{improvement:.10f}",
            "ImprovementPercent": f"{percentage:.6f}",
            "BestSeed": best_seed,
            "Runtime": f"{runtime:.6f}",
            "Valid": "True",
            "Route": str(best_route),
        }

        completed[name] = result

        # Ruajtja pas cdo instance
        temporary_file = OUTPUT_FILE.with_suffix(".tmp")

        with temporary_file.open(
            "w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file, fieldnames=FIELDS
            )

            writer.writeheader()
            writer.writerows(completed.values())

        temporary_file.replace(OUTPUT_FILE)

        print(
            f"  BEST: {best_cost:.4f} "
            f"| Improvement: {improvement:.4f} "
            f"({percentage:.2f}%)",
            flush=True
        )

    results = list(completed.values())

    previous_total = sum(
        float(row["PreviousCost"]) for row in results
    )

    final_total = sum(
        float(row["Cost"]) for row in results
    )

    improvement = previous_total - final_total

    improved = sum(
        float(row["Improvement"]) > 1e-8
        for row in results
    )

    print("\n========== FINAL RESULTS ==========")
    print(f"Completed instances: {len(results)}/55")
    print(f"Previous total cost: {previous_total:.2f}")
    print(f"New total cost: {final_total:.2f}")
    print(f"Total improvement: {improvement:.2f}")

    print(
        f"Improvement percentage: "
        f"{improvement / previous_total * 100:.2f}%"
    )

    print(f"Improved instances: {improved}")
    print(f"Unchanged instances: {len(results) - improved}")

    print(
        f"Current session time: "
        f"{time.perf_counter() - batch_start:.2f}s"
    )

    print("Results saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
