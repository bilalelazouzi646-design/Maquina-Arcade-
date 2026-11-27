# Mòdul amb els jocs de la Màquina Arcade.
# Conté dos jocs: janken() (Pedra, Paper, Tisora) i nana() (Endevinar el Número).

import random

# Importem la funció que decideix la jugada del robot (robot.py)
from robot import jugada_robot


# ---------------------------------------------------------------------------
# Funcions auxiliars
# ---------------------------------------------------------------------------

def llegir_text(missatge):
    """Demana un text a l'usuari i el retorna net (sense espais i en minúscules).

    Si l'usuari prem Ctrl+C o Ctrl+D (fi d'entrada), retorna None
    perquè el joc pugui acabar de manera controlada en lloc de petar.
    """
    try:
        return input(missatge).strip().lower()
    except (KeyboardInterrupt, EOFError):
        print("\nSortint del joc...")
        return None


# ---------------------------------------------------------------------------
# Joc 1: Pedra, Paper, Tisora
# ---------------------------------------------------------------------------

# Opcions vàlides del joc (han de coincidir amb les que retorna jugada_robot())
OPCIONS = ["pedra", "paper", "tisora"]

# Diccionari que indica què guanya cada opció: la clau guanya al valor
GUANYA_A = {
    "pedra": "tisora",   # la pedra trenca la tisora
    "paper": "pedra",    # el paper embolica la pedra
    "tisora": "paper",   # la tisora talla el paper
}

# Sinònims i dreceres que acceptem per facilitar l'entrada a l'usuari
ALIES = {
    "1": "pedra",
    "2": "paper",
    "3": "tisora",
    "tisores": "tisora",
}


def demanar_jugada():
    """Demana la jugada a l'usuari fins que sigui vàlida.

    Retorna "pedra", "paper" o "tisora", o None si l'usuari vol sortir.
    """
    while True:
        text = llegir_text("Tria (1) pedra, (2) paper o (3) tisora: ")
        if text is None:
            return None
        # Convertim les dreceres (números, plurals...) a l'opció real
        text = ALIES.get(text, text)
        if text in OPCIONS:
            return text
        # Entrada incorrecta: avisem i tornem a preguntar
        print("Opció no vàlida. Escriu pedra, paper, tisora o un número de l'1 al 3.")


def demanar_mode():
    """Pregunta el mode de joc fins que la resposta sigui vàlida.

    Retorna "primer3", "millor5" o None si l'usuari vol sortir.
    """
    print("Modes de joc:")
    print("  1. Primer a 3 victòries")
    print("  2. Millor de 5 rondes")
    while True:
        text = llegir_text("Escull un mode (1 o 2): ")
        if text is None:
            return None
        if text == "1":
            return "primer3"
        if text == "2":
            return "millor5"
        print("Resposta no vàlida. Has d'escriure 1 o 2.")


def guanyador_ronda(jugador, robot):
    """Compara les dues jugades i retorna "jugador", "robot" o "empat"."""
    if jugador == robot:
        return "empat"
    if GUANYA_A[jugador] == robot:
        return "jugador"
    return "robot"


def janken():
    """Joc de Pedra, Paper, Tisora contra el robot."""
    print("\n=== PEDRA, PAPER, TISORA ===")

    # 1) Escollim el mode de joc
    mode = demanar_mode()
    if mode is None:
        return

    # 2) Inicialitzem els marcadors
    punts_jugador = 0
    punts_robot = 0
    ronda = 0

    # 3) Bucle de rondes
    while True:
        # Condicions de final segons el mode
        if mode == "primer3":
            # Acaba quan algú arriba a 3 victòries (els empats no compten)
            if punts_jugador == 3 or punts_robot == 3:
                break
        else:
            # Millor de 5: es juguen com a màxim 5 rondes (els empats compten com a ronda).
            # També acaba abans si algú ja té 3 victòries, perquè l'altre ja no el pot atrapar.
            if ronda == 5 or punts_jugador == 3 or punts_robot == 3:
                break

        ronda += 1
        print(f"\n--- Ronda {ronda} ---")

        # Demanem la jugada a l'usuari i en generem una per al robot
        jugada = demanar_jugada()
        if jugada is None:
            return
        robot = jugada_robot()
        print(f"Tu: {jugada}  |  Robot: {robot}")

        # Decidim qui guanya la ronda i actualitzem la puntuació
        resultat = guanyador_ronda(jugada, robot)
        if resultat == "jugador":
            punts_jugador += 1
            print(f"Guanyes la ronda! ({jugada} guanya a {robot})")
        elif resultat == "robot":
            punts_robot += 1
            print(f"El robot guanya la ronda! ({robot} guanya a {jugada})")
        else:
            print("Empat! Ningú suma punt.")

        # Mostrem el marcador després de cada ronda
        print(f"Marcador -> Tu: {punts_jugador}  Robot: {punts_robot}")

    # 4) Anunciem el guanyador final
    print("\n=== RESULTAT FINAL ===")
    print(f"Tu: {punts_jugador}  Robot: {punts_robot}")
    if punts_jugador > punts_robot:
        print("Enhorabona, has guanyat la partida!")
    elif punts_robot > punts_jugador:
        print("El robot ha guanyat la partida. Una altra vegada serà!")
    else:
        # Només pot passar al mode "Millor de 5" si hi ha empats
        print("La partida ha acabat en empat!")


# ---------------------------------------------------------------------------
# Joc 2: Endevinar el Número
# ---------------------------------------------------------------------------

MINIM = 1
MAXIM = 100


def nana():
    """Joc d'endevinar un número secret entre 1 i 100."""
    print("\n=== ENDEVINA EL NÚMERO ===")
    print(f"He pensat un número entre {MINIM} i {MAXIM}. Endevina'l!")

    # 1) Generem el número secret i inicialitzem el comptador d'intents
    secret = random.randint(MINIM, MAXIM)
    intents = 0

    # 2) Bucle: demanem números fins que l'usuari l'encerti
    while True:
        text = llegir_text("Escriu un número: ")
        if text is None:
            return

        # Convertim el text a enter; si no és un número, tornem a preguntar
        try:
            numero = int(text)
        except ValueError:
            print("Això no és un número enter. Torna-ho a provar.")
            continue

        # Comprovem que el número estigui dins del rang permès
        if numero < MINIM or numero > MAXIM:
            print(f"El número ha d'estar entre {MINIM} i {MAXIM}.")
            continue

        # Només comptem els intents vàlids
        intents += 1

        # 3) Donem pistes o felicitem si l'ha encertat
        if numero > secret:
            print("Massa alt")
        elif numero < secret:
            print("Massa baix")
        else:
            paraula = "intent" if intents == 1 else "intents"
            print(f"Felicitats! Has encertat el número {secret} en {intents} {paraula}!")
            break
