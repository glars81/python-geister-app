from .geister import Geist, Geisterjunge

class Geisterjaeger():

    HUNTERS = []
    def __init__(self, name: str):
        self.name = name
        self.spukliste = []

    def get_name(self):
        return self._name
    def set_name(self, name):
        self._name = name
    name = property(get_name, set_name)    

    def fangen(self, other) -> bool:
        if not isinstance(other, Geist):
            print(f"{type(other).__name__}: keine Geister hier!")
            return False
        if isinstance(other, Geisterjunge):
            print(f"{other.name}: Zielgeist ist ein Geisterjunge!")
            return False
        if not other.sichtbar:
            print(f"{other.name}: Zielgeist unsichtbar!")
            return False
        if other.gefangen:
            print(f"{other.name}: Zielgeist shon gefangen!")
            return False
        
        other.gefangen = True
        self.spukliste.append(other)
        print(f"{other.name}: Zielgeist GETROFFEN!")
        return True

    def __str__(self):
        return f"{type(self).__name__}: {self.name}"