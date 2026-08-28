#!/usr/bin/env python
import os
import sys
import warnings
from pathlib import Path

from datetime import datetime

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information


def _load_local_env() -> None:
    """Load project .env into process env if present."""
    env_path = Path(__file__).resolve().parents[2] / ".env"
    if not env_path.exists():
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue

        key, value = stripped.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


def run():
    """
    Run the crew.
    """
    _load_local_env()

    from phototrip_planner.crew import PhototripPlanner

    inputs = {
        "topic": "landscape photography",
    }

    try:
        results = PhototripPlanner().crew().kickoff(inputs=inputs)
        
        print("\n\n=== FINAL DECISION ===\n\n")
        print(results.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

if __name__ == "__main__":
    run()