

class Employee:
    def __init__(self,i,f,j,l,m,b):
        self.ismi = i
        self.familyasi = f
        self.ishga_joylashgan_sanasi = j
        self.lavozimi = l
        self.maoshi = m
        self.bonusi = b
    def set_bonus(self):
        if self.maoshi < 10_000_000:
            self.bonusi = self.maoshi * 0.25
            

e = Employee("Ali","Komilov","2019-yil 15-oktiyabr","oddi ishchi",8_000_000,0)
e.set_bonus()
print(f"Ismi: {e.ismi},familyasi: {e.familyasi}, ishga kirgan yili: {e.ishga_joylashgan_sanasi},lavozimi:{e.lavozimi}, oyligi {e.maoshi}, bonusi:{e.bonusi}")