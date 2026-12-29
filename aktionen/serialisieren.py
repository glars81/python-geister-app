import json
from pathlib import Path
from template import Geist, Schleimgeist, Kannibalengeist, Geisterjunge
from template import Geisterjaeger

GEIST_TYPES = {
    "Geist" : Geist,
    "Schleimgeist" : Schleimgeist,
    "Kannibalengeist" : Kannibalengeist,
    "Geisterjunge" : Geisterjunge
}


def json_einlesen(pfad):
    try:
        with open(pfad, "r", encoding="utf-8") as datei:
            daten = json.load(datei)    
    except FileNotFoundError as e:
        raise e
    except json.JSONDecodeError as e:
        raise e
    return daten

def deserialisieren(geister):

    for geist_daten in geister:
        neuer_geist = erstelle_geist(**geist_daten)
        Geist.GHOSTS.append(neuer_geist)

def deserialisieren_jaeger(jaeger):

    for jaeger_daten in jaeger:
        neuer_jaeger = erstelle_jaeger(**jaeger_daten)
        Geisterjaeger.HUNTERS.append(neuer_jaeger)

def serialisieren(geister: list):
    """Wandelt eine Liste von Geistobjekten in eine Liste von Dictionaries um. Die Dictionaries können später als JSON-Datei gespeichert werden"""
    
    daten = []
    for ghost in geister:
        geist_dict = {
            "typ": type(ghost).__name__,
            "name": ghost.name,
            "groesse": ghost.groesse
        }
        daten.append(geist_dict)
    return daten

def json_speicher(daten, pfad):
    with open(pfad, "w", encoding="utf-8") as datei:
        json.dump(daten, datei, indent=4)



def erstelle_geist(typ: str, name: str, groesse: int):

    try:
        geist = GEIST_TYPES[typ](name, groesse)
        return geist
    except ValueError as e:
        print(e)

def erstelle_jaeger(typ: str, name: str):

    jaeger_types = {
        "Geisterjaeger" : Geisterjaeger
    }

    try:
        jaeger = jaeger_types[typ](name)
        return jaeger
    except ValueError as e:
        print(e)