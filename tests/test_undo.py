import json as std_json
import pytest

from structures import Catalog
from errors import CatalogError
from catalog_json import dump_catalog_to_json, get_catalog_from_json, add_json_data_to_catalog
from .conftest import make_music

# ----- +3: undo последней операции -----

def test_undo_add(catalog):
    catalog.add(make_music(ID="m1"))
    catalog.undo()
    assert len(catalog) == 0


def test_undo_remove_restores_original_order(catalog):
    for i in range(3):
        catalog.add(make_music(ID=f"m{i}"))
    catalog.remove("m1")
    catalog.undo()
    assert [m.ID for m in catalog] == ["m0", "m1", "m2"]
