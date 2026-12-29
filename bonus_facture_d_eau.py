volume = int(input("Volume en m³ : "))

if volume >= 0:
    prix = 0

    if volume <= 6:
        prix = volume * 2

    if volume > 6 and volume <= 20:
        prix = 6 * 2 + (volume - 6) * 5

    if volume > 20:
        prix = 6 * 2 + 14 * 5 + (volume - 20) * 8

    print(f"Prix à payer : {prix:.2f} DH")

else:
    print("Erreur")