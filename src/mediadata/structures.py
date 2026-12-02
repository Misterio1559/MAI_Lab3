from dataclasses import dataclass
from errors import ObjectNotFound, SameID, InvalidObject, MusicStructureError

@dataclass
class Music:
    ID: str
    name: str
    category: str
    year: int
    durability: int
    author: str
    album: str

    def __init__(self, ID, name, category, year, durability, author, album):
        if type(ID) is str and type(name) is str and type(category) is str and type(year) is int and \
                type(durability) is int and type(author) is str and type(album) is str and ID != "" and \
                name != "" and category != "" and durability >= 0 and author != "":
            self.ID = ID
            self.name = name
            self.category = category
            self.year = year
            self.durability = durability
            self.author = author
            self.album = album
        else:
            raise MusicStructureError("Типы введённых переменных не соответствуют требуемым для этого объекта.")


    def get_dict(self):
        return {"ID": self.ID, "name": self.name, "category": self.category, "year": self.year,
                  "durability": self.durability, "author": self.author, "album": self.album}


class Catalog:

    def __init__(self):
        self.music: dict[str, Music] = {}
        self.undo_info = ()

    def add(self, item):
        if type(item) != Music:
            raise InvalidObject("Вводимый объект не является экземпляром класса Music.")

        for i in self.music.keys():
            if i == item.ID:
                raise SameID("Объект с таким ID уже существует.")
        self.music[item.ID] = item
        self.undo_info = (self.remove, item.ID)

    def get(self, item_id):
        ids = tuple(filter(lambda x: x == item_id, self.music.keys()))
        if len(ids) == 0:
            raise ObjectNotFound("Объект с id", item_id, "не найден.")
        return self.music[ids[0]]

    def remove(self, item_id):
        items = tuple(filter(lambda x: x == item_id, self.music.keys()))
        if len(items) == 0:
            raise ObjectNotFound("Объект с id", item_id, "не найден.")
        self.undo_info = (self.add, self.music[items[0]])
        del self.music[items[0]]

    def find_by_category(self, category):
        return list(filter(lambda x: x.category == category, self.music.values()))

    def find_by_name(self, name):
        return list(filter(lambda x: name.lower() in x.name.lower(), self.music.values()))

    def __contains__(self, item):
        return item in self.music.values()

    def __len__(self):
        return len(self.music)

    def __iter__(self):
        """Возвращает в порядке возрастания по ID по лексикографическому смыслу элементы каталога"""
        keys = list(self.music.keys())
        keys.sort()
        for i in keys:
            yield self.music[i]

    def undo(self):
        if not len(self.undo_info):
            return "Nothing to undo"
        else:
            self.undo_info[0](self.undo_info[1])
            self.undo_info = ()
            return "Done"