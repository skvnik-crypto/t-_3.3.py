print("*** Arvu numbrid ***")  # Oli ', nüüd "
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # lisasin ")"
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0   # == oli vale, = on õige
    suurim = 0
    b = arv
    while b > 0:
        number = b % 10
        summa += number   # =+ oli vale, += on õige
        kogus += 1
        b = b // 10   # tab
        if number > suurim:
            suurim = number
    print("Arvus on", kogus, "numbrit")   # lisasin komat
    print("Numbrite summa:", summa)
    print("Suurim number on:", suurim)
