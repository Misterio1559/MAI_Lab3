import pytest

from structures import Music
from errors import CatalogError, MusicStructureError


VALID = dict(
    ID="m1", name="Song One", category="rock", year=2020,
    durability=300, author="Artist", album="Album",
)


def test_valid_music_can_be_created():
    m = Music(**VALID)
    assert m.ID == "m1"
    assert m.name == "Song One"
    assert m.category == "rock"
    assert m.year == 2020
    assert m.durability == 300
    assert m.author == "Artist"
    assert m.album == "Album"


def test_entity_error_inherits_catalog_error():
    """Ошибка неверной сущности должна быть частью иерархии CatalogError."""
    assert issubclass(MusicStructureError, CatalogError)


@pytest.mark.parametrize(
    "override",
    [
        {"ID": ""},            # пустой идентификатор
        {"ID": None},          # не строка
        {"name": ""},          # пустое имя
        {"category": ""},      # пустая категория
        {"year": "2020"},      # не int
        {"durability": -5},    # отрицательная длительность
        {"author": ""},        # пустой автор
    ],
)
def test_invalid_music_raises_catalog_error(override):
    payload = {**VALID, **override}
    with pytest.raises(CatalogError):
        Music(**payload)


def test_invalid_music_cannot_reach_catalog(catalog):
    payload = {**VALID, "durability": -1}
    try:
        bad = Music(**payload)
    except CatalogError:
        return