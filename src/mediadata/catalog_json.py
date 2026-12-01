from structures import Catalog, Music
from json import dump, load
from errors import SameID, CorruptedFile, InvalidFormat


def dump_catalog_to_json(catalog: Catalog, filepath):
    data = dict()
    data['version'] = "0.0.0.1"
    data['objects'] = []
    for i in catalog:
        data['objects'].append(i.get_dict())

    with open(filepath, "w", encoding="utf-8") as json_file:
        dump(data, json_file, indent=4)

def get_catalog_from_json(filepath) -> Catalog:
    result_catalog = Catalog()
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            data = load(file)
        try:
            if data['version'] != "0.0.0.1":
                raise InvalidFormat("Формат указанного json не поддерживается данной программой.\n"
                                    "Поддерживаемая версия: 0.0.0.1")
            for i in data["objects"]:
                try:
                    result_catalog.add(Music(**i))
                except SameID as e:
                    print(e)
        except Exception as e:
            raise InvalidFormat
    except InvalidFormat as e:
        raise
    except Exception as e:
        raise CorruptedFile("Файл json повреждён или не существует")
    return result_catalog

def add_json_data_to_catalog(catalog: Catalog, filepath: str):
    res_catalog = Catalog()
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            data = load(file)
        try:
            if data['version'] != "0.0.0.1":
                raise InvalidFormat("Формат указанного json не поддерживается данной программой.\n"
                                    "Поддерживаемая версия: 0.0.0.1")
            for i in data["objects"]:
                try:
                    res_catalog.add(Music(**i))
                except SameID as e:
                    print(e)
        except Exception as e:
            raise InvalidFormat
    except Exception as e:
        raise CorruptedFile("Файл json повреждён или не существует")
    for i in res_catalog:
        catalog.add(i)