class Vektor:
    def __init__(self,v:list[int]):
        self.Zahlen = v
        self.Dimension = len(v)
    def VektorAnzeigen(self):
        print(self.Zahlen)    
class Rechner:
    def erkennen(self):
        temp = ""
        if(self.rechnung.count("\\cdot") != 0):                               
            return self.Vektorerkennung("\\cdot")
        elif(self.rechnung.count("+") != 0):
            return self.Vektorerkennung("+")
        else:
            return 0
    def Vektorerkennung(self, rechenzeichen):
            links = self.rechnung[:self.rechnung.find(rechenzeichen)]                
            rechts = self.rechnung[self.rechnung.find(rechenzeichen) + len(rechenzeichen) + 1:]                
            if links.startswith("\\left(\\begin{array}{c}"):                                                
                    links = links[links.find("\\left(\\begin{array}{c}") + 23:links.find("\\end{array}\\right)")]
                    temp = []
                    while links != "":
                        temp.append(int(links[0:links.find("\\\\")]))
                        links = links[links.find("\\\\") +3:]
                    links = Vektor(temp)
                    print(links.Zahlen)
                    print(rechts)
            
            if rechts.startswith("\\left(\\begin{array}{c}"):                               
                print(2)                         
                rechts = rechts[rechts.find("\\left(\\begin{array}{c}") + 23:rechts.find("\\end{array}\\right)")]
                temp = []
                print(rechts)
                while rechts != "":
                    temp.append(int(rechts[0:rechts.find("\\\\")]))
                    rechts = rechts[rechts.find("\\\\") +3:]
                rechts = Vektor(temp)
                print(rechts.Zahlen)

            if rechenzeichen == "\\cdot":
                return self.Skalarprodukt(links,rechts)
            else:
                return self.Vektorplus(links,rechts)
    def Vektorplus(self, v1:Vektor, v2:Vektor):
        erg = []
        for i in range(v1.Dimension):
            erg.append(v1.Zahlen[i] + v2.Zahlen[i])
        return Vektor(erg)
    
    def Skalarprodukt(self, v1:Vektor, v2:Vektor):
        erg = 0
        for i in range(v1.Dimension):
            erg += v1.Zahlen[i] * v2.Zahlen[i]
        return erg
    def __init__(self, s:str):
        self.rechnung = s
        self.ergebnis = self.erkennen()
e = Rechner("\\left(\\begin{array}{c} 1 \\\\ 0 \\\\ 1 \\end{array}\\right) + \\left(\\begin{array}{c} 1 \\\\ 2 \\\\ 3 \\end{array}\\right)")
print(e.ergebnis.Zahlen)