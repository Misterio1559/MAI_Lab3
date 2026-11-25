import pytest

from structures import Catalog
from errors import CatalogError, ObjectNotFound, SameID, InvalidObject
from .conftest import make_music


def test_add_and_get(catalog, sample_music):
    catalog.add(sample_music)
    assert catalog.get("m1") is sample_music


def test_get_missing_raises(catalog):
    with pytest.raises(ObjectNotFound):
        catalog.get("nope")


def test_remove(catalog, sample_music):
    catalog.add(sample_music)
    catalog.remove("m1")
    assert len(catalog) == 0
    with pytest.raises(ObjectNotFound):
        catalog.get("m1")


def test_remove_missing_raises_domain_error(catalog):
    with pytest.raises(ObjectNotFound):
        catalog.remove("nope")


def test_duplicate_id_forbidden(catalog):
    catalog.add(make_music(ID="dup"))
    with pytest.raises(SameID):
        catalog.add(make_music(ID="dup", name="Other"))
    assert len(catalog) == 1


def test_add_non_music_raises(catalog):
    with pytest.raises((InvalidObject, CatalogError)):
        catalog.add({"ID": "x"})


def test_contains_accepts_id(catalog):
    catalog.add(make_music(ID="m1"))
    assert "m1" in catalog
    assert "m2" not in catalog


def test_len(catalog):
    assert len(catalog) == 0
    catalog.add(make_music(ID="m1"))
    catalog.add(make_music(ID="m2"))
    assert len(catalog) == 2


def test_catalog_instances_are_isolated():
    c1, c2 = Catalog(), Catalog()
    c1.add(make_music(ID="m1"))
    assert len(c2) == 0
