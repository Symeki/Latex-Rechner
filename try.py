def klammerShit(z:list)->str:
    erg:str = ""
    for i in range(len(z)):
        ergAnfang:str = erg[:erg.find(".")]
        ergEnde:str = erg[erg.find(".") + 1:]
        if i > 0:
            if z[i-1] + 1 is z[i]:
                erg = ergAnfang + "(.)" + ergEnde
            else:
                if z[i] - i != 0 and len(z) != 0 and z[i]-i <= z[len(z) - 1] - erg.count("("):
                    tmp:str = ""
                    for j in range(z[i] - i):
                        tmp = tmp + "()"
                    tmp = tmp[:len(tmp) - 1] + "." + ")"
                    erg = ergAnfang + tmp + ergEnde
                else:
                    tmp:str = ""
                    for j in range((z[-1] - erg.count("("))):
                        tmp = tmp + "()"
                    print(tmp + str(z[-1]) + " " + str(erg.count("(")))
                    tmp = tmp[:len(tmp) - 1] + "." + ")"
                    erg = ergAnfang + tmp + ergEnde
        else:
            tmp:str = ""
            for j in range (z[i]):
                tmp = tmp + "()"
            erg = tmp[:len(tmp) - 1] + ".)"
    erg = erg[:erg.find(".")] + erg[erg.find(".") + 1:]
    if len(z) != 0:
        if erg.count("(") > z[-1]:
            print(str(z) + ",\t\t " +erg + "\t!Zu viele Klammern!")
        elif erg.count("(") != erg.count(")"):
            print(str(z) + ",\t\t " +erg + "\t!Falsch geklammert!")
        else:
            print(str(z) + ",\t\t " +erg)
    else:
        print(str(z) + ",\t\t " +erg)
def potenzmenge_1_n(n)->list[str]:
    basis:list = list(range(1, n + 1))
    potenzmenge:list = [[]]

    for element in basis:
        potenzmenge += [teilmenge + [element] for teilmenge in potenzmenge]
    for e in potenzmenge:
        klammerShit((e))
    return potenzmenge
#potenzmenge_1_n(5)
#klammerShit([3,5])                         
klammerShit([2,4,5])                         
