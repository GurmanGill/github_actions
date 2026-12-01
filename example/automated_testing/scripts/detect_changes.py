import json
import os
import sys
from pathlib import Path


def detect_components(files: list[str]) -> list[str]:
    components = set()

    prefix = "examples/automated_testing/"

    python_files = {
        f"{prefix}src/calculator.py",
        f"{prefix}src/weather_api.py",
        f"{prefix}tests/test_calculator.py",
        f"{prefix}tests/test_weather_api.py",
    }

    spark_files = {
        f"{prefix}src/transformations.py",
        f"{prefix}tests/test_transformations.py",
        f"{prefix}requirements.txt",
    }

    shared_files = {
        f"{prefix}requirements-unit.txt",
        f"{prefix}pyproject.toml",
        f"{prefix}src/__init__.py",
    }

    for file in files:
        if file in python_files:
            components.add("python")

        elif file in spark_files:
            components.add("spark")

        elif file in shared_files:
            components.update(["python", "spark"])

        elif file.startswith((".github/workflows/", ".github/actions/")):
            components.update(["python", "spark"])

        elif file.startswith(prefix) and not file.endswith(".md"):
            components.update(["python", "spark"])

    return sorted(components)


def main():
    changed_files = Path(sys.argv[1]).read_text().splitlines()

    components = detect_components(changed_files)

    outputs = {
        "python_changed": str("python" in components).lower(),
        "spark_changed": str("spark" in components).lower(),
        "has_changes": str(bool(components)).lower(),
        "components": json.dumps(components),
    }

    output_path = os.environ.get("GITHUB_OUTPUT")

    for key, value in outputs.items():
        print(f"{key}={value}")

        if output_path:
            with open(output_path, "a") as output:
                output.write(f"{key}={value}\n")


if __name__ == "__main__":
    main()