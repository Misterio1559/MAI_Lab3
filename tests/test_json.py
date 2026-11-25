import json as std_json
import pytest

from structures import Catalog
from catalog_json import (
    dump_catalog_to_json,
    get_catalog_from_json,
    add_json_data_to_catalog,
)
from errors import CorruptedFile, InvalidFormat
from .conftest import make_music


def _write(path, payload):
    path.write_text(std_json.dumps(payload), encoding="utf-8")


def test_json_roundtrip(tmp_path):
    c = Catalog()
    c.add(make_music(ID="m1", name="A", category="rock"))
    c.add(make_music(ID="m2", name="B", category="jazz"))

    path = tmp_path / "cat.json"
    dump_catalog_to_json(c, str(path))

    assert path.exists()

    loaded = get_catalog_from_json(str(path))
    assert [m.ID for m in loaded] == ["m1", "m2"]
    assert loaded.get("m1").name == "A"
    assert loaded.get("m2").category == "jazz"


def test_json_root_contains_format_version(tmp_path):
    c = Catalog()
    c.add(make_music(ID="m1"))
    path = tmp_path / "cat.json"
    dump_catalog_to_json(c, str(path))

    data = std_json.loads(path.read_text(encoding="utf-8"))
    assert "0.0.0.1" == data['version']


def test_corrupted_json_raises_corrupted_file(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{ this is not valid json", encoding="utf-8")

    with pytest.raises(CorruptedFile):
        get_catalog_from_json(str(path))


def test_unknown_format_version_raises_invalid_format(tmp_path):
    path = tmp_path / "v999.json"
    _write(path, {"version": '999', "objects": []})

    with pytest.raises(InvalidFormat):
        get_catalog_from_json(str(path))


def test_missing_format_version_raises(tmp_path):
    path = tmp_path / "no_version.json"
    _write(path, {"objects": []})

    with pytest.raises((CorruptedFile, InvalidFormat)):
        get_catalog_from_json(str(path))


def test_no_partial_change_on_corrupted_load(catalog, tmp_path):
    catalog.add(make_music(ID="m1"))

    bad = tmp_path / "bad.json"
    bad.write_text("not json at all", encoding="utf-8")

    with pytest.raises(CorruptedFile):
        add_json_data_to_catalog(catalog, str(bad))

    assert "m1" in catalog
    assert len(catalog) == 1


def test_no_partial_change_on_invalid_object_in_middle(catalog, tmp_path):
    catalog.add(make_music(ID="m1"))

    doc = {
        "version": 1,
        "objects": [
            make_music(ID="m2").get_dict(),
            {  # битая запись
                "ID": "m3", "name": "X", "category": "rock",
                "year": "not-int", "durability": 1,
                "author": "A", "album": "B",
            },
        ],
    }
    path = tmp_path / "mid_bad.json"
    _write(path, doc)

    with pytest.raises(Exception):
        add_json_data_to_catalog(catalog, str(path))

    assert "m1" in catalog
    assert "m2" not in catalog
    assert "m3" not in catalog
    assert len(catalog) == 1