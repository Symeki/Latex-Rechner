class Vektor:
    def __init__(self,v:list[int]):
        self.Zahlen = v
        self.Dimension = len(v)
    def VektorAnzeigen(self):
        print(self.Zahlen)    