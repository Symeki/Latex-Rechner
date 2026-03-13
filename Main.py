from re import Match
from unittest import case
#Selbsterstellte Klassen
from Vektor import Vektor
from Vektorrechner import Vektorrechner
class Rechner:    
    def erkennen(self):  
        tmp = ""      
        self.rechnung = self.rechnung.replace(" ", "")
        while(self.rechnung.count("\\cdot") != 0 or
               self.rechnung.count("+") != 0 or
               self.rechnung.count("\\rangle") != 0):
            if(self.rechnung.count("\\cdot") != 0):                               
                tmp = self.Erkennungsversuch(self.rechnung.split("\\cdot",2), "\\cdot")
                match tmp:
                    case [v1, v2] if isinstance(v1, Vektor) and isinstance(v2, Vektor):
                        tmp = Vektorrechner.Skalarprodukt(tmp)
                    case [v1, v2] if isinstance(v1, int) and isinstance(v2, int):
                        tmp = v1 * v2
                    case [v1, v2] if isinstance(v1, Vektor) and isinstance(v2, int):
                        tmp = Vektorrechner.Vektormal(v2, v1)
                    case [v1, v2] if isinstance(v1, int) and isinstance(v2, Vektor):
                        tmp = Vektorrechner.Vektormal(v1, v2)
                    case _:
                        self.temp = tmp[0] + "\\cdot" + tmp[1]
            elif(self.rechnung.count("\\rangle") != 0):
                print(Rechner(self.rechnung[self.rechnung.find("\\langle") + 7:self.rechnung.find("\\rangle")]).ergebnis)
                #print(Rechner(self.rechnung[self.rechnung.find("\\langle") + 7:self.rechnung.find("\\end{array}\\right)") + 18]).ergebnis)
                tmp = Vektorrechner.Skalarprodukt(self.Erkennungsversuch([self.rechnung[self.rechnung.find("\\langle") + 7:self.rechnung.find("\\end{array}\\right)") + 18], self.rechnung[self.rechnung.find("\\end{array}\\right)") + 18:self.rechnung.find("\\rangle")]], "\\rangle"))
            elif(self.rechnung.count("+") != 0):
                tmp = Vektorrechner.Vektorplus(self.Erkennungsversuch(self.rechnung.split("+",2), "+"))
            if self.temp != "":
                self.rechnung = self.rechnung.replace(self.temp, self.ConvertToLatex(tmp)) 
            else:
                return tmp
        return 0
    def ConvertToLatex(self, o):
        match o:
            case o if isinstance(o, int):
                return str(o)
            case o if isinstance(o, Vektor):
                erg = "\\left(\\begin{array}{c}"
                for i in range(o.Dimension):
                    erg += str(o.Zahlen[i]) + "\\\\"
                erg += "\\end{array}\\right)"
                return erg
    def Erkennungsversuch(self, sa, rechenzeichen):
        erg = []
        for s in sa:
            match s:
                case s if s.isdigit():
                    erg.append(int(s))
                case s if s.startswith("\\left(\\begin{array}{c}"):
                    erg.append(Vektor([int(x) for x in(s[22:s.find("\\end{array}\\right)")].split("\\\\"))]))
                    if not s.endswith("\\end{array}\\right)") and s.count("\\end{array}\\right)") != 2:                        
                        self.temp = sa[0] + rechenzeichen + sa[1]
        print(erg)
        return erg 
    def __init__(self, s:str):
        self.rechnung = s
        self.temp = ""
        self.ergebnis = self.ConvertToLatex(self.erkennen())
e = Rechner(input("Geben Sie eine Rechnung ein: "))
print(e.ergebnis)