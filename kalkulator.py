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
        resultat = tall + tall2
        print(tall, "+", tall2, "=", resultat)
    elif valgt == 2:
        resultat = tall - tall2
        print(tall, "-", tall2, "=", resultat)
    elif valgt == 3:
        resultat = tall * tall2
        print(tall, "*", tall2, "=", resultat)
    elif valgt == 4:
        if tall2 == 0:
            print("du kan ikke dele på 0")
            continue
        else:
            resultat = tall / tall2
            print(tall, "/", tall2, "=", resultat)
    elif valgt == 5:
        resultat = tall ** tall2
        print(tall, "^", tall2, "=", resultat)
    elif valgt == 6:
        resultat = tall2 * tall / 100
        print(tall, "% av", tall2, "=", resultat)
    else:
        print("ugyldig valg")
        continue

    igjen = input("start på nytt? (ja/nei): ").lower()

    if igjen == "ja":
        # spør brukeren om de vil fortsette å bruke resultatet i et nytt regnestykke eller starte med et nytt tall:
        fortsett = input("vil du fortsette å regne med tallet " + str(resultat) + "? (ja = bruk " + str(resultat) + " nei = nytt tall): ").lower()
        if fortsett == "ja":
            tall = resultat
        # spør om nytt tall hvis brukeren svelger det:
        else:
            tall = float(input("skriv et tall:"))