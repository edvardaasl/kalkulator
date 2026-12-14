
# kalkulator.py
historikk = []

# spør om første tall én gang, utenfor løkken:
tall = float(input("skriv et tall: "))

# løkke som gjør at kalkulatoren kan brukes flere ganger:
igjen = "ja"
while igjen == "ja":
    # spør bruker om tall2 og hva de vil gjøre med det:
    valgt = int(input("hva vil du gjøre med tallet? (1 = pluss, 2 = minus, 3 = gange, 4 = dele, 5 = potens, 6 = prosent): "))
    tall2 = float(input("skriv tall nr 2: "))

    # hva programmet skal gjøre med tallene:
    if valgt == 1:
        tegn = "+"
        resultat = tall + tall2
    elif valgt == 2:
        tegn = "-"
        resultat = tall - tall2
    elif valgt == 3:
        tegn = "*"
        resultat = tall * tall2
    elif valgt == 4:
        if tall2 == 0:
            print("du kan ikke dele på 0")
            continue # fortsetter til starten av while-løkken
        else:
            tegn = "/"
            resultat = tall / tall2
    elif valgt == 5:
        tegn = "^"
        resultat = tall ** tall2
    elif valgt == 6:
        tegn = "% av"
        resultat = tall2 * tall / 100
    else:
        print("ugyldig valg")
        continue # fortsetter til starten av while-løkken
    # priner ut regnestykket og legger det til i historikken:
    regnestykke = str(tall) + " " + tegn + " " + str(tall2) + " = " + str(resultat)
    print(regnestykke)
    historikk.append(regnestykke) # legger regnestykket til i historikken

    # meny for å fortsette med svaret, starte med nytt tall, vise historikk, tømme historikk eller avslutte:
    ferdig_med_meny = False
    while not ferdig_med_meny:
        print()
        print("1. fortsett med svaret")
        print("2. nytt tall")
        print("3. vis historikk")
        print("4. tøm historikk")
        print("5. avslutt")
        meny = input("velg: ")

        # hva som skjer når brukeren velger et alternativ:
        if meny == "1":
            tall = resultat
            ferdig_med_meny = True
        elif meny == "2":
            tall = float(input("skriv et tall: "))
            ferdig_med_meny = True
        elif meny == "3":
            if len(historikk) == 0:
                print("historikken er tom")
            else:
                print("historikk:")
            for nr, linje in enumerate(historikk, 1):
                print(nr, ": ", linje, sep="")
        elif meny == "4":
            historikk.clear()
            print("historikken er tømt")
        elif meny == "5":
            igjen = "nei"
            ferdig_med_meny = True
            print("avslutter kalkulatoren...")
        else:
            print("ugyldig valg, prøv igjen...")