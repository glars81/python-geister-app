from pathlib import Path
from template import Geist, Geisterjaeger, Geisterjunge, Kannibalengeist
from aktionen import json_einlesen, deserialisieren, deserialisieren_jaeger, serialisieren, json_speicher

def test_serialisiert_geister_zu_dictionaries():
    geist1 = Geist("Slimey", 5)
    geist2 = Geisterjunge("Casper", 3)
    geister = [geist1, geist2] 
    daten = serialisieren(geister)
    assert daten == [{
            "typ" : "Geist", 
            "name" : "Slimey", 
            "groesse" : 5
        },
        {
            "typ" : "Geisterjunge", 
            "name" : "Casper", 
            "groesse" : 3
        }]