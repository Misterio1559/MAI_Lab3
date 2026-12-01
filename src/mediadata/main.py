from structures import Catalog, Music
from catalog_json import dump_catalog_to_json, add_json_data_to_catalog
from pathlib import Path

c = Catalog()
c.add(Music(ID="m2",
    name="Song two",
    category="rock",
    year=2020,
    durability=300,
    author="Artist",
    album="Album"))
path = Path(__file__).parent / "cat.json"
try:
    add_json_data_to_catalog(c, str(Path(__file__).parent / "filepath"))
except Exception as e:
    print(e)
dump_catalog_to_json(c, str(path))
