import random


igeheimeZahl = random.randint(1, 100)

versuche = 0

print("Ich habe mir eine Zahl zwischen 1 und 100 ausgedacht, errate welche Zahl!")

while True:
    iZahl = int(input("Rate die Zahl: "))
    versuche += 1

    if iZahl < igeheime_zahl:
        print("Die Zahl ist höher!")
    elif iZahl > igeheime_zahl:
        print("Die Zahl ist niedriger!")
    else:
        print(f"Richtig! Du hast die Zahl in {versuche} Versuchen erraten!")
        break