import random
import robot


def janken():
    print("\n--- PEDRA, PAPER, TISORA ---")

    # Creem el robot
    maquina = robot.robot()

    # Preguntem el mode fins que sigui 1 o 2
    mode = input("Tria el mode (1 = primer a 3 victòries, 2 = millor de 5 rondes): ")
    while mode != "1" and mode != "2":
        print("Mode no vàlid. Escriu 1 o 2.")
        mode = input("Tria el mode (1 = primer a 3 victòries, 2 = millor de 5 rondes): ")

    # Marcador
    punts_jugador = 0
    punts_robot = 0
    rondes = 0

    # Bucle de rondes
    jugant = True
    while jugant:
        rondes = rondes + 1
        print("\nRonda", rondes)

        # Demanem la jugada fins que sigui correcta
        jugador = input("Pedra, paper o tisora? ").lower()
        while jugador != "pedra" and jugador != "paper" and jugador != "tisora":
            print("Això no és vàlid. Escriu pedra, paper o tisora.")
            jugador = input("Pedra, paper o tisora? ").lower()

        # Jugada del robot
        jugada = maquina.playing()
        print("El robot ha tret:", jugada)

        # Comparem les jugades
        if jugador == jugada:
            print("Empat!")
        elif jugador == "pedra" and jugada == "tisora":
            print("Guanyes la ronda!")
            punts_jugador = punts_jugador + 1
        elif jugador == "paper" and jugada == "pedra":
            print("Guanyes la ronda!")
            punts_jugador = punts_jugador + 1
        elif jugador == "tisora" and jugada == "paper":
            print("Guanyes la ronda!")
            punts_jugador = punts_jugador + 1
        else:
            print("El robot guanya la ronda!")
            punts_robot = punts_robot + 1

        # Mostrem el marcador
        print("Marcador -> Tu:", punts_jugador, " Robot:", punts_robot)

        # Mirem si la partida s'ha acabat
        if punts_jugador == 3 or punts_robot == 3:
            jugant = False
        if mode == "2" and rondes == 5:
            jugant = False

    # Resultat final
    print("\nResultat final -> Tu:", punts_jugador, " Robot:", punts_robot)
    if punts_jugador > punts_robot:
        print("Has guanyat la partida!")
    elif punts_robot > punts_jugador:
        print("El robot guanya la partida...")
    else:
        print("La partida acaba en empat!")


def nana():
    print("\n--- ENDEVINA EL NÚMERO ---")
    print("He pensat un número entre 1 i 100.")

    # Número secret i comptador d'intents
    secret = random.randint(1, 100)
    intents = 0
    encertat = False

    # Bucle fins que l'encertis
    while not encertat:
        resposta = input("Quin número és? ")

        # Comprovem que sigui un número
        if not resposta.isdigit():
            print("Això no és un número. Torna-ho a provar.")
        else:
            numero = int(resposta)

            # Comprovem que estigui entre 1 i 100
            if numero < 1 or numero > 100:
                print("El número ha d'estar entre 1 i 100.")
            else:
                # Comptem l'intent i donem una pista
                intents = intents + 1
                if numero > secret:
                    print("Massa alt")
                elif numero < secret:
                    print("Massa baix")
                else:
                    print("Felicitats! L'has encertat en", intents, "intents!")
                    encertat = True
