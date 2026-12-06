from pathlib import Path
from typing import Any

from prayoadmii_lib import console


def _parse_value(value: str) -> Any:
    value = value.strip()

    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]

    lowered = value.lower()

    if lowered == "true":
        return True

    if lowered == "false":
        return False

    if lowered in {"none", "null"}:
        return None

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value)
    except ValueError:
        pass

    return value

class Env:
    def __init__(self, path: Path, data: dict[str, Any]):
        self.path = path
        self.data = data

    def get(self, key: str, default: Any = None) -> Any:
        data = self.data.get(key, default)

        if data is None:
            console.warn(f"Value Of Key '{str(key)}' Was Not Found In Your ENV File! Will Return Default Value! ({str(default)})")

            return default
        else:
            return data

def load(filename: str | Path = ".env") -> Env:
    path = Path(filename)

    if not path.is_absolute():
        path = Path.cwd() / path

    path = path.resolve()

    data: dict[str, Any] = {}

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            key = key.strip()
            value = value.strip()

            data[key] = _parse_value(value)

    return Env(path, data)