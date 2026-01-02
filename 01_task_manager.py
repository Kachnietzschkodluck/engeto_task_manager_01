ukoly = []

def hlavni_menu():
    print(
        "1 - Přidat úkol",
        "2 - Zobrazit úkoly",
        "3 - Odstranit úkol",
        "4 - Konec programu",
        sep="\n"
    )

    volba = input("Vyber možnost: ")

    if volba == "1":
        pridat_ukol()
    elif volba == "2":
        zobrazit_ukoly()
    elif volba == "3":
        odstranit_ukol()
    elif volba == "4":
        print("Konec programu.")
        return
    else:
        print("Neplatná volba, zkus to znovu.")

    hlavni_menu()

def pridat_ukol():
    while True:
        nazev = input("Zadej název úkolu: ")
        popis = input("Zadej popis úkolu: ")
        if nazev and popis:
            ukoly.append({"nazev": nazev, "popis": popis})
            print("Úkol přidán!\n")
            break
        else:
            print("Název i popis musí být vyplněny. Zkus to znovu.\n")

def zobrazit_ukoly():
    if not ukoly:
        print("Žádné úkoly k zobrazení.\n")
        return
    for i, ukol in enumerate(ukoly, start=1):
        print(
            f"{i}. {ukol['nazev']} - {ukol['popis']}\n",
            end=""
            )

def odstranit_ukol():
    if not ukoly:
        print("Žádné úkoly k odstranění.\n")
        return
    
    for i, ukol in enumerate(ukoly, start=1):
        print(f"{i}. {ukol['nazev']} - {ukol['popis']}")

    while True:
        cislo = input("Zadej číslo úkolu k odstranění: ")
        if cislo.isdigit():
            cislo = int(cislo)
            if 1 <= cislo <= len(ukoly):
                odstraneny = ukoly.pop(cislo - 1)
                print(f"Úkol '{odstraneny['nazev']}' byl odstraněn.\n")
                break
            else:
                print("Neplatné číslo, zkus to znovu.\n")
        else:
            print("Musíš zadat číslo. Zkus to znovu.\n")

if __name__ ==  "__main__":
    hlavni_menu()
