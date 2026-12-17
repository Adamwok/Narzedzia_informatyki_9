"""Demo module illustrating common lint and formatting fixes with Ruff."""

import json
import secrets
from pathlib import Path
from typing import Any

TENANT_DATA = {"a": 1, "b": 2, "c": 3}
CONFIG = {"currency": "PLN", "tax": 0.23, "late_fee": 50}
EXAMPLE_DATA = {
    "rent": 2000,
    "utilities": 300,
    "overdue_days": 5,
    "late_fee": 50,
    "name": "John Doe",
    "history": [
        {"month": 1, "year": 2024, "total": 2300},
        {"month": 2, "year": 2024, "total": 2500},
    ],
    "notes": "Good tenant",
    "metadata": {
        "move_in_date": "2020-01-01",
        "lease_end_date": "2025-01-01",
    },
}


def load_apartments(
    path: str | None = "data/apartments.json",
    cache: list[Any] | None = None,
) -> list[Any]:
    """Load apartments from a JSON file, optionally reusing a cache list."""
    if path is None:
        print("no path")
        return []
    if cache is None:
        cache = []
    if len(cache) > 0:
        return cache
    with Path(path).open(encoding="utf-8") as file:
        data = json.load(file)
    cache.extend(data)
    return cache


class RentManager:
    """Manage demo rent calculations, tenants, and billing summaries."""

    def __init__(
        self,
        name: str,
        apartments: list[Any] | None = None,
        tenants: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        """Initialize the rent manager with optional apartments and tenants."""
        self.name = name
        self.apartments: list[Any] = apartments if apartments is not None else []
        self.tenants: dict[str, dict[str, Any]] = tenants if tenants is not None else {}
        self.history: list[dict[str, Any]] = []
        self._last_error: str | None = None

    def add_tenant(self, tenant_id: str, tenant: dict[str, Any]) -> bool:
        """Add or update a tenant record by identifier."""
        if tenant_id in self.tenants:
            print("already exists")
        self.tenants[tenant_id] = tenant
        return True

    def calculate_bill(
        self,
        tenant_id: str,
        month: int,
        year: int,
        discount: float = 0,
    ) -> float | None:
        """Calculate the monthly bill for a tenant."""
        if tenant_id not in self.tenants:
            return None
        base = self.tenants[tenant_id].get("rent", 0)
        utilities = self.tenants[tenant_id].get("utilities", 0)
        total = base + utilities
        if discount:
            total -= total * discount
        if month == 2 and year % 4 == 0:
            total += 1
        if total == 0:
            print("weird")
        self.history.append(
            {"tenant": tenant_id, "month": month, "year": year, "total": total}
        )
        return round(total, 2)

    def mark_overdue(self, tenant_id: str, days: int) -> None:
        """Record overdue days and apply a late fee when applicable."""
        fee = CONFIG["late_fee"] if days > 7 else 0
        self.tenants[tenant_id]["overdue_days"] = days
        self.tenants[tenant_id]["late_fee"] = fee

    def export_summary(self, output_file: str = "summary.txt") -> str:
        """Export billing history summary to a text file."""
        lines = [
            (
                f"Tenant: {item['tenant']} Month: {item['month']} "
                f"Year: {item['year']} Total: {item['total']}\n"
            )
            for item in self.history
        ]
        with Path(output_file).open("w", encoding="utf-8") as file:
            file.write("".join(lines))
        return output_file


def random_adjustments(values: list[int]) -> list[int]:
    """Apply random adjustments to non-negative values up to 1000."""
    adjusted = []
    for value in values:
        if value < 0:
            continue
        if value > 1000:
            break
        adjusted.append(value + secrets.randbelow(11) - 5)
    return adjusted


def normalize_names(names: list[str]) -> list[str]:
    """Strip whitespace and convert names to title case."""
    return [name.strip().title() for name in names if name]


def _simulate_request(attempt: int, payload: dict[str, Any]) -> dict[str, Any]:
    """Simulate a single network request that fails on the second attempt."""
    if attempt == 1:
        raise ValueError("network")
    return {"status": "ok", "payload": payload}


async def fake_api_call(
    payload: dict[str, Any],
    retries: int = 3,
) -> dict[str, Any] | None:
    """Simulate an asynchronous API call with retries."""
    response: dict[str, Any] | None = None
    for attempt in range(retries):
        try:
            response = _simulate_request(attempt, payload)
            break
        except ValueError:
            response = {"status": "error"}
    return response


def pretty_print_tenants(tenants: dict[str, Any]) -> None:
    """Print tenant keys and values."""
    for key, value in tenants.items():
        print(key, value)


def _is_valid_triple(x: int, y: int, z: int) -> bool:
    """Validate that three positive integers satisfy demo thresholds."""
    return (
        x > 0
        and y > 0
        and z > 0
        and x + y + z > 50
        and x * y * z > 5000
        and len({x, y, z}) == 3
    )


def do_many_things(
    data: dict[str, Any],
    *,
    flag: bool = True,
    x: int = 10,
    y: int = 20,
    z: int = 30,
) -> dict[Any, Any]:
    """Run several demo operations and return the collected output."""
    numbers = [1, 2, 3, 4, 5]
    names = ["alice", "bob", "charlie", "dan"]
    output: dict[Any, Any] = dict(data)

    for index, number in enumerate(numbers):
        output[index] = number * number

    for name in names:
        output[name] = name.upper() if flag else name.lower()

    if _is_valid_triple(x, y, z):
        print("complex condition met for validated values")

    items = [1, 2, 3]
    for item in items:
        print(item)

    first = 1
    second = 2
    third = 3
    if first + second + third > 0:
        print("ambiguous vars")

    return output


def parse_amount(amount: str) -> float:
    """Parse a PLN amount string into a float, returning 0.0 on failure."""
    try:
        cleaned = amount.replace("PLN", "").strip()
        return float(cleaned)
    except (ValueError, AttributeError) as error:
        print("parse error", error)
        return 0.0


def dead_code_example(x: int) -> str:
    """Classify an integer as negative, zero, or positive."""
    if x < 0:
        return "negative"
    if x == 0:
        return "zero"
    return "positive"


def main() -> None:
    """Run the demo rent management workflow."""
    apartments = load_apartments()
    manager = RentManager("Demo", apartments=apartments)
    manager.add_tenant("T1", {"name": "Jan", "rent": 2200, "utilities": 320})
    manager.add_tenant("T2", {"name": "Eva", "rent": 2800, "utilities": 410})

    bill = manager.calculate_bill("T1", 2, 2024, discount=0.1)
    print("Bill:", bill)

    manager.mark_overdue("T1", 10)
    manager.export_summary("tmp_summary.txt")

    print(do_many_things({"x": 1}, flag=True, x=12, y=25, z=30))
    print(parse_amount(" 1234.50 PLN "))


if __name__ == "__main__":
    main()
