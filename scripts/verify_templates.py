import argparse
import json
import sys
from pathlib import Path


MAXIMUM_N = 17
RESOURCE_NAME = "Online_Resource_1.json"
WIDTHS = (6, 6, 8, 10, 10, 10, 8)
FIELDS = ("n", "m", "colours", "action", "palettes", "endpoints", "state")


def required_pairs(maximum: int = MAXIMUM_N) -> set[tuple[int, int]]:
    return {(n, m) for n in range(5, maximum + 1, 2) for m in range(5, 2 * n - 2, 2)}


def is_index(value: object, size: int) -> bool:
    return type(value) is int and 0 <= value < size


def check_action(tau: list[int], n: int, m: int) -> bool:
    q = 2 * n - 1
    if not isinstance(tau, list) or len(tau) != q or not all(is_index(c, q) for c in tau) or len(set(tau)) != q:
        return False
    lengths = set()
    for start in range(q):
        colour, length = tau[start], 1
        while colour != start:
            colour, length = tau[colour], length + 1
        lengths.add(length)
    return m in lengths and lengths <= {1, m}


def check_matrix(matrix: list[list[int]], n: int) -> bool:
    return isinstance(matrix, list) and len(matrix) == n and all(isinstance(row, list) and len(row) == n and all(is_index(c, 2 * n - 1) for c in row) for row in matrix)


def check_palettes(matrix: list[list[int]], tau: list[int]) -> bool:
    n, q = len(matrix), len(tau)
    inverse = [0] * q
    for colour, image in enumerate(tau):
        inverse[image] = colour
    for x in range(n):
        palette = list(matrix[x]) + [inverse[matrix[y][x]] for y in range(n) if y != x]
        if sorted(palette) != list(range(q)):
            return False
    return True


def check_endpoints(matrix: list[list[int]], tau: list[int]) -> bool:
    n = len(matrix)
    return all(matrix[x][x] != tau[matrix[y][y]] for x in range(n) for y in range(n) if x != y)


def verify_entry(entry: dict) -> dict:
    n, m = entry.get("n"), entry.get("m")
    if type(n) is not int or type(m) is not int or n < 3 or m < 3:
        raise ValueError("A template requires integers n and m, both at least 3")
    tau, matrix = entry.get("tau"), entry.get("matrix")
    action = check_action(tau, n, m)
    usable = action and check_matrix(matrix, n)
    palettes = usable and check_palettes(matrix, tau)
    endpoints = usable and check_endpoints(matrix, tau)
    results = {"action": action, "palettes": palettes, "endpoints": endpoints}
    record = {"n": n, "m": m, "colours": 2 * n - 1}
    record.update({name: "PASSED" if value else "FAILED" for name, value in results.items()})
    record["state"] = "PASSED" if all(results.values()) else "FAILED"
    return record


def verify_file(path: Path, maximum: int = MAXIMUM_N) -> tuple[list[dict], list[str]]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("templates"), list) or not all(isinstance(entry, dict) for entry in data["templates"]):
        raise ValueError("The file must contain a list of templates")
    records = [verify_entry(entry) for entry in data["templates"]]
    pairs = [(record["n"], record["m"]) for record in records]
    required = required_pairs(maximum)
    problems = [f"invalid template for n={r['n']}, m={r['m']}" for r in records if r["state"] == "FAILED"]
    problems += [f"missing pair n={n}, m={m}" for n, m in sorted(required - set(pairs))]
    problems += [f"unexpected pair n={n}, m={m}" for n, m in sorted(set(pairs) - required)]
    problems += [f"repeated pair n={n}, m={m}" for n, m in sorted(set(pairs)) if pairs.count((n, m)) > 1]
    return records, problems


def default_path() -> Path:
    script = Path(__file__).resolve()
    beside = script.with_name(RESOURCE_NAME)
    return beside if beside.is_file() else script.parents[1] / "results" / "complete_graphs" / RESOURCE_NAME


def print_columns(values: tuple) -> None:
    print(" | ".join(str(value).ljust(width) for value, width in zip(values, WIDTHS)), flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify conditions (7) and (8) for the templates on complete graphs.")
    parser.add_argument("path", nargs="?", type=Path, default=None)
    path = parser.parse_args().path or default_path()
    try:
        records, problems = verify_file(path)
    except (OSError, ValueError) as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1
    print_columns(FIELDS)
    for record in records:
        print_columns(tuple(record[field] for field in FIELDS))
    for problem in problems:
        print(f"FAILED: {problem}")
    passed = sum(record["state"] == "PASSED" for record in records)
    print(f"{passed} of {len(required_pairs())} required templates verified" if not problems else "Verification failed")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
