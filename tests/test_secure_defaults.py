import os
import subprocess
import sys


def test_lab_disabled_by_default():
    env = os.environ.copy()
    env.pop("AGENTTRACE_LAB_MODE", None)

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from main import app; "
            "assert '/lab/agent/run' not in "
            "app.openapi()['paths']"
        ],
        env=env,
        capture_output=True,
        text=True
    )

    assert result.returncode == 0, result.stderr
