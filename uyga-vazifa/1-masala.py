class Avto:
    def __init__(self,N,r,n,p,t):
        self.nomi = N
        self.rangi = r
        self.narxi = n
        self.probegi = p
        self.tezligi = t
    def  update_probeg(self,yangi_probeg):
        self.probegi =  yangi_probeg
    def update_narx(self, yangi_narx):
        self.narxi = yangi_narx
avto1 = Avto("Malibu","Qora",14000,50000,240)
avto1.update_probeg(50000)
avto1.update_narx(14000)
print(f"Modeli: {avto1.nomi}, rangi: {avto1.rangi}, narxi: {avto1.narxi} $ , probeg: {avto1.probegi}, tezligi: {avto1.tezligi}")
                                                                                                             