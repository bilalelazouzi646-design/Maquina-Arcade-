import jocs

while True:
    print("\n--- BENVINGUT/DA AL MINI ARCADE ---")
    print("1. Jugar a Pedra, Paper, Tisora")
    print("2. Jugar a Endevinar el Número")
    print("S. Sortir")

    opcio = input("Tria una opció: ").strip().upper()

    if opcio == "1":
        jocs.janken()
    elif opcio == "2":
        jocs.nana()
    elif opcio == "S":
        print("Gràcies per jugar! Fins aviat 👋")
        break
    else:
        print("❌ Opció no vàlida. Torna-ho a provar.")