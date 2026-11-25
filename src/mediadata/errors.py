class CatalogError(Exception):
    pass

class ObjectNotFound(CatalogError):
    pass

class SameID(CatalogError):
    pass

class InvalidObject(CatalogError):
    pass


class JsonOperationError(CatalogError):
    pass

class InvalidFormat(CatalogError):
    pass

class CorruptedFile(CatalogError):
    pass


class MusicStructureError(CatalogError):
    pass