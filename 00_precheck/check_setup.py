"""Run: python 00_precheck/check_setup.py"""
import sys

assert sys.version_info >= (3, 12), f"Need Python 3.12+, got {sys.version}"
assert sys.prefix != sys.base_prefix, "Activate venv first: source .venv/bin/activate"

import fastapi
import pytest
import sqlalchemy

print("Python", sys.version.split()[0])
print("fastapi", fastapi.__version__)
print("sqlalchemy", sqlalchemy.__version__)
print("pytest", pytest.__version__)
print("Setup OK")
