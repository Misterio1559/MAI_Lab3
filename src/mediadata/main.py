from structures import Catalog, Music
from catalog_json import dump_catalog_to_json
from pathlib import Path

c = Catalog()
c.add(Music(ID="m1",
    name="Song One",
    category="rock",
    year=2020,
    durability=300,
    author="Artist",
    album="Album"))
path = Path(__file__) / "cat.json"
dump_catalog_to_json(c, str(path))