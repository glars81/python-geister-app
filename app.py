import json
import random
from pathlib import Path

from template import Geist, Geisterjaeger, Geisterjunge, Kannibalengeist, Schleimgeist

# from aktionen import json_einlesen, deserialisieren, deserialisieren_jaeger, serialisieren, json_speicher
# from aktionen import geist_fressen, geist_schleimen_lassen, geist_spuken_lassen, geist_erstellen, geister_anzeigen, zufallsauswahl

from aktionen import *

JSON_PATH = Path(__file__).resolve().parent / "ghosts.json"
daten = json_einlesen(JSON_PATH)
deserialisieren(daten)

JSON_PATH_2 = Path(__file__).resolve().parent / "hunters.json"
daten2 = json_einlesen(JSON_PATH_2)
deserialisieren_jaeger(daten2)

menu = {1: ("Alle Geister anzeigen", geister_anzeigen),
        2: ("Neuen Geist ertstellen", geist_erstellen),
        3: ("Geist spuken lassen", geist_spuken_lassen),
        4: ("Schleimgeist schleimen lassen", geist_schleimen_lassen),
        5: ("Geist fressen lassen", geist_fressen),
        6: ("Zufallsauswahl", zufallsauswahl),
        0: ("Programm beenden", None)
        }

while True:
    print()
    print("--- MENU -----------------")
    for key, (value, _)  in menu.items():
        print(f" {key} : {value} ")
    try:
        eingabe = int(input("\nNummer eingeben: "))
    except ValueError:
        print("\n                    Vorsicht! Versuche nochmal!")                

    else:
        if eingabe == 0:
            geister_data = serialisieren(Geist.GHOSTS)
            json_speicher(geister_data, JSON_PATH)
            print("Und Tschüss!")
            break
        else:
            text, funktion = menu[eingabe]
            funktion()        
        