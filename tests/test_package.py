from pathlib import Path

import tomllib

from cmwhisper import __version__


def test_package_version():
    root = Path(__file__).resolve().parents[1]
    with (root / "pyproject.toml").open("rb") as file:
        metadata = tomllib.load(file)

    assert __version__ == metadata["project"]["version"]
