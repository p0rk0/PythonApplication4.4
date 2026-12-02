print("*** Arvu uurimine ***")
print()
while True: #Lisasin kooloni 
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #Lisasin lõppu juurde ühe sulu
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == "0":
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv #Lisasin siia selle juurde
    summa = 0
    suurim = 0 #Kustutasin ühe võrdusmärgi
    while b > 0:
        number = b % 10 #Muutsin kaldkriipsu protsendiks
        summa += number
        if number > suurim:
            suurim = number
        b = b // 10
    print("Numbrite summa:" , summa) #Lisasin argumentide vahele koma
    print("Suurim number:", suurim)
    print()
    b = arv
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi  == arv : #Lisasin võrdusmärgi
        print("Arv on palindroom") #Parandasin jutumärgid ära
    else: #Lisasin kooloni
        print("Arv ei ole palindroom")