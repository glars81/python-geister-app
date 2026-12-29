from template import Geist, Geisterjunge, Kannibalengeist, Schleimgeist, Geisterjaeger
import random


def geister_anzeigen():
    if len(Geist.GHOSTS) == 0:
        print("\n                    Keiner da! Stell dir ein Geist vor!")
    elif len(Geist.GHOSTS) != 0:     
        print("\n                    Da sind wir!\n")
    for ghost in Geist.GHOSTS:
        print(ghost)

def geist_erstellen():

    ghosts_types = {1:"Geist", 
              2:"Schleimheist",
              3:"Kannibalengeist",
              4: "Geisterjunge"}

    print("\n                    Lass uns ein neuen Geist erstellen!")
    for key, value in ghosts_types.items():
        print(f" {key} : {value} ")
    try:
        typ = int(input("\nNummer eingeben: "))
        name = input("Name: ")
        groesse = int(input("Grösse eingeben: "))
    except ValueError:
        print("\n                    Hei, wir brauchen eine Nummer hier!")
    else:
        if typ == 1:
            for ghost in Geist.GHOSTS:
                try:
                    if name == ghost.name:
                        raise ValueError("\n                    Name bereits vorhanden!")
                except ValueError as e:
                        print(e)
                        break
            else:
                dein_ghost = Geist(name, groesse)
                Geist.GHOSTS.append(dein_ghost)
        elif typ == 2:
            for ghost in Geist.GHOSTS:
                try:
                    if name == ghost.name:
                        raise ValueError("\n                    Name bereits vorhanden!")
                except ValueError:
                        print("\n                    Name bereits vorhanden!")
                        break
            else:
                dein_ghost = Schleimgeist(name, groesse)
                Geist.GHOSTS.append(dein_ghost)
        elif typ == 3:
            for ghost in Geist.GHOSTS:
                try:
                    if name == ghost.name:
                        raise ValueError("\n                    Name bereaits vorhanden!")
                except ValueError as e:
                    print(e)
                    break
            else:
                dein_ghost = Kannibalengeist(name, groesse)
                Geist.GHOSTS.append(dein_ghost)
        elif typ == 4:
            for ghost in Geist.GHOSTS:
                try:
                    if name == ghost.name:
                        raise ValueError("\n                    Name bereaits vorhanden!")
                except ValueError as e:
                    print(e)
                    break
            else:
                dein_ghost = Geisterjunge(name, groesse)
                Geist.GHOSTS.append(dein_ghost)

def geist_spuken_lassen():
    geist_name = input("\n                    Wem willst du hören: ")
    geraeusch = input ("\n                    Rufe den Geist: ")    
    for ghost in Geist.GHOSTS:
        if geist_name == ghost.name:
            ghost.spuken(geraeusch)
            break
    else:
        print("\n                    Dieses Geist ist nicht im Haus! Versuche nochmal!")

def geist_schleimen_lassen():
    geist_name = input("\n                    Wem willst du hören: ")
    for ghost in Geist.GHOSTS:
        if geist_name == ghost.name and isinstance(ghost, Schleimgeist):
            print(ghost.schleimen())
            break
    else:
        print("\n                    Dieses Geist ist nicht da" "\n                    Oder kann nicht schleimen")

def geist_fressen():
    geist = input("\n                    Wähle dein Kannibalgeist: ")
    victim_geist = input("\n                    Wer soll gefressen werden? ")
    for ghost in Geist.GHOSTS:
        if geist == ghost.name and isinstance(ghost, Kannibalengeist):
            for victim in Geist.GHOSTS:
                if victim_geist == victim.name and isinstance(victim, Geist) and not isinstance(victim, Kannibalengeist):
                    ghost.fressen(victim)
                    break
        else:
            print("\n                    Geist nicht gefunden" "\n                    Oder darf nicht gefressen werden!")
            break
    else:
        print("Kannibalgeist nicht gefunfen!")

def zufallsauswahl():
    zufallsjaeger = random.choice(Geisterjaeger.HUNTERS)
    print(f"Zufallsjäger: {zufallsjaeger.name}")                        

    for zufallsjunge in Geist.GHOSTS:
        if isinstance(zufallsjunge, Geisterjunge):
            
            if all(zufallsgeist.gefangen 
                    for zufallsgeist in Geist.GHOSTS
                    if not isinstance(zufallsgeist, Geisterjunge)):
                print("Alle Geister sind gefangen! GAME OVER!")
                
            else:
                zufallsgeist = random.choice(Geist.GHOSTS)
                while zufallsgeist.gefangen or isinstance(zufallsgeist, Geisterjunge):
                    zufallsgeist = random.choice(Geist.GHOSTS)
                zufallsjunge.materialisieren(zufallsgeist)
                print(f"Zufallsgeist: {zufallsgeist.name}")
                
                fangziel = random.choice(Geist.GHOSTS)
                fangerfolg = zufallsjaeger.fangen(fangziel)
                if fangerfolg:
                    print(f"{zufallsgeist.name}: erfolgreich gefangen!")
                else: 
                    print(f"{zufallsgeist.name}: nicht gefangen!")
                
                if not zufallsgeist.gefangen:
                    zufallsjunge.dematerialisieren(zufallsgeist)

                print([geist.name for geist in zufallsjaeger.spukliste])
                
            break
    else:
        raise ValueError("Ungültiger Geisterjunge!")   