import importlib

import anatolia

MODULES = ["agents", "macro", "simulation", "risk", "rag", "ingestion", "research"]


def test_version():
    assert anatolia.__version__ == "0.1.0"


def test_modules_importable():
    for name in MODULES:
        importlib.import_module(f"anatolia.{name}")
