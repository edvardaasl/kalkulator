# løkke som gjør at kalkulatoren kan brukes flere ganger:
igjen = "ja"
while igjen == "ja":

    # spørr bruker om tall og hva de skal gjøre med det:
    tall = float(input("skriv et tall: "))
    valgt = int(input("hva vil du gjøre med tallet? (1 = pluss, 2 = minus, 3 = gange, 4 = dele, 5 = potens, 6 = prosent): "))
    tall2 = float(input("skriv tall nr 2: "))

    # hva koden skal gjøre med tallene:
    if valgt == 1:
        print(tall, "+", tall2, "=", tall + tall2)
    elif valgt == 2:
        print(tall, "-", tall2, "=", tall - tall2)
    elif valgt == 3:
        print(tall, "*", tall2, "=", tall * tall2)
    elif valgt == 4:
        if tall2 == 0:
            print("du kan ikke dele på 0")
        else:
            print(tall, "/", tall2, "=", tall / tall2)
    elif valgt == 5:
        print(tall, "^", tall2, "=", tall ** tall2)
    elif valgt == 6:
        print(tall, "% av", tall2, "=", tall * tall2 / 100)
    else:
        print("ugyldig valg")

    igjen = input("fortsett? (ja/nei): ").lower()


