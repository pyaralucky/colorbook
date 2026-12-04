"""Selects which book profile to build.

Set the BOOK environment variable (default: animals), e.g.
    BOOK=dinosaurs python build.py
A profile lives in src/books/<name>/profile.py; that folder is also put on
sys.path so its art modules can be imported by name.
"""
import importlib
import os
import sys

NAME = os.environ.get("BOOK", "animals")
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
_DIR = os.path.join(_HERE, "books", NAME)
if not os.path.isdir(_DIR):
    raise SystemExit(f"unknown book '{NAME}' (no folder {_DIR})")
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)
P = importlib.import_module(f"books.{NAME}.profile")
