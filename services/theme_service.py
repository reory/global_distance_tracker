"""Persistence and application of the user's light/dark appearance preference."""

import shelve
from pathlib import Path

import customtkinter as ctk

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

SETTINGS_DB = str(DATA_DIR / "app_settings")
THEME_KEY = "appearance_mode"


def get_saved_mode() -> str:
    """Return the previously saved mode ('Light' or 'Dark').

    Falls back to the current customtkinter/OS default if nothing has
    been saved yet (e.g. first run).
    """

    with shelve.open(SETTINGS_DB) as db:
        return db.get(THEME_KEY, ctk.get_appearance_mode())


def save_mode(mode: str) -> None:
    """Persist the given appearance mode so it's restored on next launch."""

    with shelve.open(SETTINGS_DB) as db:
        db[THEME_KEY] = mode


def apply_mode(mode: str) -> None:
    """Apply an appearance mode ('Light' or 'Dark') to the running app."""

    ctk.set_appearance_mode(mode)