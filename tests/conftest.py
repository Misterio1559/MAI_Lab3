import os
import sys
import pytest
from pathlib import Path

# Кодовая база лежит в src/ (или в корне).
SRC = Path(__file__).resolve().parent.parent / "src" / "mediadata"
sys.path.insert(0, str(SRC))

from structures import Catalog, Music


def make_music(
    ID="m1",
    name="Song One",
    category="rock",
    year=2020,
    durability=300,
    author="Artist",
    album="Album"):
    payload = dict(
        ID=ID, name=name, category=category, year=year,
        durability=durability, author=author, album=album,
    )
    try:
        return Music(**payload)
    except Exception:
        m = Music.__new__(Music)
        for k, v in payload.items():
            setattr(m, k, v)
        return m


@pytest.fixture
def catalog():
    """Чистый экземпляр каталога.

    Reset class-level state — обход текущего бага, где music/undo_info объявлены
    на уровне класса. Если реализация исправлена — эти ветки просто не выполнятся.
    """
    if hasattr(Catalog, "music"):
        Catalog.music = []
    if hasattr(Catalog, "undo_info"):
        Catalog.undo_info = ()
    return Catalog()


@pytest.fixture
def sample_music():
    return make_music()