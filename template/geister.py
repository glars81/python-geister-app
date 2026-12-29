class Geist():
    GHOSTS = []
    sounds = {1: "Boo",
              2: "Booya",
              3: "Boooyaaa",
              4: "Booooyaaaa",
              5: "Booooyyaaaahaha"}

    def __init__(self, name: str, groesse: int):
        self.name = name
        self.groesse = groesse
        self.sichtbar = False
        self.gefangen = False
    
    def get_gefangen(self):
        return self._gefangen
    def set_gefangen(self, status: bool):
        self._gefangen = status
    gefangen = property(get_gefangen, set_gefangen)

    def get_sichtbar(self):
        return self._sichtbar
    def set_sichtbar(self, sichtbarkeit: bool):
        self._sichtbar = sichtbarkeit
    sichtbar = property(get_sichtbar, set_sichtbar)    

    def get_name(self):
        return self._name
    def set_name(self, name: str):
        self._name = name
    name = property(get_name, set_name)
    
    def get_groesse(self):
        return self._groesse
    def set_groesse(self, groesse: int):
        try: 
            if 0 <= groesse <= 20:
                self._groesse = groesse
            else:
                raise ValueError("Ungültige Grösse!")
        except ValueError as e:
            print(e)
    groesse = property(get_groesse, set_groesse)

    def spuken(self, gruselgeraeusch: str):
        sound = print(f"Selber \n{gruselgeraeusch*100}")
        return sound

    def __str__(self):
        return f"{type(self).__name__}: {self.name} | {self.groesse} Hertz"

class Schleimgeist(Geist):

    def __init__(self, name, groesse):
        super().__init__(name, groesse)

    def schleimen(self):
        sound = Schleimgeist.sounds[self.groesse]
        return sound
    def __str__(self):
        return f"{super().__str__()}"

class Kannibalengeist(Geist):

    def __init__(self, name, groesse):
        super().__init__(name, groesse)

    def fressen(self, other):
        
        if self.groesse <= other.groesse:
            print ("\n                    Du bist zu klein!")
        else:     
            self.groesse = self.groesse + other.groesse
            other.groesse = other.groesse - other.groesse
            print(f"\n                    Ich fresse dich! {other.name}")
    
    
    def __str__(self):
        return f"{super().__str__()}"

class Geisterjunge(Geist):
    def __init__(self, name, groesse):
        super().__init__(name, groesse)

    def spuken(self, other):
        print(f"Ein Lächeln für dich, {other.name}")

    def materialisieren(self, other):
        if isinstance(other, Geisterjunge):
            print("Ups, ein Geisterjunge kann nicht materialisiert werden..")
        else:
            other.sichtbar = True
            return other

    def dematerialisieren(self, other):
            other.sichtbar = False
            print(f"{other.name}: unsichtbar!")    