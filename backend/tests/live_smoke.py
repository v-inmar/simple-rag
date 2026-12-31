"""Opt-in live journey through the isolated stack. Incurs provider usage."""
import subprocess

from live_journey import verify
from restart_check import compose


if __name__ == "__main__":
    live = compose + ["-f", "compose.services-test.yaml", "-f", "compose.live.yaml"]
    try:
        subprocess.run(live + ["up", "--build", "--wait", "-d"], check=True)
        subprocess.run(live + ["exec", "-T", "library", "python", "-c",
                               "import os; assert os.environ['PGDATABASE'] == 'rag_test'"], check=True)
        verify()
    finally:
        subprocess.run(compose + ["up", "--build", "--wait", "-d"], check=True)
