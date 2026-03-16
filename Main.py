from re import Match
from unittest import case
#Selbsterstellte Klassen
from Vektor import Vektor
from Vektorrechner import Vektorrechner
class Rechner:  
    def erkennen(self):                      
        if(self.rechnung.count("\\cdot") != 0):                               
            self.rechnungen[self.rechnung] = self.Erkennungsversuch(self.rechnung.split("\\cdot",2), "\\cdot")
            match self.rechnungen[self.rechnung]:
                case [v1, v2] if isinstance(v1, Vektor) and isinstance(v2, Vektor):
                    self.rechnungen[self.rechnung] = Vektorrechner.Skalarprodukt(self.rechnungen[self.rechnung])
                case [v1, v2] if isinstance(v1, int) and isinstance(v2, int):
                    self.rechnungen[self.rechnung] = v1 * v2
                case [v1, v2] if isinstance(v1, Vektor) and isinstance(v2, int):
                    self.rechnungen[self.rechnung] = Vektorrechner.Vektormal(v2, v1)
                case [v1, v2] if isinstance(v1, int) and isinstance(v2, Vektor):
                    self.rechnungen[self.rechnung] = Vektorrechner.Vektormal(v1, v2)                    
        elif(self.rechnung.count("\\rangle") != 0): 
            if self.rechnung.count("+") != 0:
                tmp = Rechner(self.rechnung[self.rechnung.find("\\langle") + 7:self.rechnung.find("\\rangle")])
                self.ReplaceInErgebnis(tmp)
            self.rechnungen[self.rechnung] = self.ConvertToLatex(Vektorrechner.Skalarprodukt(self.Erkennungsversuch([self.rechnung[self.rechnung.find("\\langle") + 7:self.rechnung.find("\\end{array}\\right)") + 18], self.rechnung[self.rechnung.find("\\end{array}\\right)") + 18:self.rechnung.find("\\rangle")]], "\\rangle")))
            self.ergebnis = self.rechnungen[self.rechnung]
        elif(self.rechnung.count("+") != 0):
            b = [str("".join(reversed(x))) for x in self.rechnung.split("+",2)]
            for i in range(len(b)):
                if b[i].count(")thgir\\}yarra{dne") > 1:
                    b[i] = b[i][:b[i].find("c{}yarra{nigeb\\(tfel\\") + 21]
            b = [str("".join(reversed(x))) for x in b]
            self.rechnungen[b[0] + "+" + b[1]] = self.ConvertToLatex(Vektorrechner.Vektorplus(self.Erkennungsversuch(b, "+")))
            #self.rechnungen[self.rechnung] = Vektorrechner.Vektorplus(self.Erkennungsversuch(self.rechnung.split("+",2), "+"))
        #return self.rechnungen[self.rechnung]
    def ReplaceInErgebnis(self,d:Rechner):   
        for key, value in d.rechnungen.items():
            self.rechnungen[key] = value
        for key in self.rechnungen: 
            if key in self.rechnung:
                self.rechnung = self.rechnung.replace(key, self.rechnungen[key])  
    def ConvertToLatex(self, o):
        match o:
            case o if isinstance(o, int):
                return str(o)
            case o if isinstance(o, Vektor):
                erg = "\\left(\\begin{array}{c}"
                for i in range(o.Dimension -1):
                    erg += str(o.Zahlen[i]) + "\\\\" 
                erg += str(o.Zahlen[o.Dimension -1]) + "\\end{array}\\right)"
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
        return erg 
    def __init__(self, s:str):
        self.rechnung = s.replace(" ", "")
        self.temp = ""
        self.rechnungen = {}
        self.ergebnis = "#"
        self.erkennen()
        
e = Rechner(input("Geben Sie eine Rechnung ein: "))
print(e.ergebnis)