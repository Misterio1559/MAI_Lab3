import pytest

from structures import Catalog
from .conftest import make_music


def test_find_by_category(catalog):
    catalog.add(make_music(ID="m1", category="rock"))
    catalog.add(make_music(ID="m2", category="jazz"))
    catalog.add(make_music(ID="m3", category="rock"))

    result = catalog.find_by_category("rock")
    assert {m.ID for m in result} == {"m1", "m3"}


def test_find_by_name_case_insensitive(catalog):
    catalog.add(make_music(ID="m1", name="Hello World"))
    catalog.add(make_music(ID="m2", name="Another Song"))

    assert {m.ID for m in catalog.find_by_name("hello")} == {"m1"}
    assert {m.ID for m in catalog.find_by_name("WORLD")} == {"m1"}
    assert {m.ID for m in catalog.find_by_name("song")} == {"m2"}
    assert catalog.find_by_name("no-match") == []


def test_search_returns_new_list(catalog):
    """Поиск не должен отдавать внутренний изменяемый список."""
    catalog.add(make_music(ID="m1", category="rock"))
    result = catalog.find_by_category("rock")
    result.append("junk")
    result.clear()
    assert len(catalog) == 1
    assert len(catalog.find_by_category("rock")) == 1


def test_iteration_order_is_insertion_order(catalog):
    for i in range(5):
        catalog.add(make_music(ID=f"m{i}"))
    assert [m.ID for m in catalog] == [f"m{i}" for i in range(5)]


def test_iteration_order_documented():
    """Требование: порядок итерации документирован."""
    doc = Catalog.__iter__.__doc__ or ""
    assert doc.strip() != "", "__iter__ должен документировать порядок итерации"