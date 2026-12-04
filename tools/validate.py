import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = json.loads((root / "data/device_catalogue.json").read_text())
assert len(rows) == 52
assert len({row["enable_parameter"] for row in rows}) == len(rows)
for row in rows:
    assert row["bus_parameter"] == row["enable_parameter"] + 1
    assert row["wire_lsg_id"] is None
print("Catalogue validation passed")
