from Vektor import Vektor
class Vektorrechner:
    @staticmethod
    def Vektormal(v1:int, v2:Vektor):
        erg = []
        for i in range(v2.Dimension):
            erg.append(v1 * v2.Zahlen[i])
        return Vektor(erg) 
    @staticmethod          
    def Vektorplus(v:list[Vektor]):
        erg = []
        for i in range(v[0].Dimension):
            erg.append(v[0].Zahlen[i] + v[1].Zahlen[i])
        return Vektor(erg)
    @staticmethod
    def Skalarprodukt(v1:Vektor, v2:Vektor):
        erg = 0
        for i in range(v1.Dimension):
            erg += v1.Zahlen[i] * v2.Zahlen[i]
        return erg
