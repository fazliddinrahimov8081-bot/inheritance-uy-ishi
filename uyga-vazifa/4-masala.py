
class Phone:
    def __init__(self,b,m,n,y):
        self.brend = b
        self.model = m
        self.narx = n 
        self.yil = y
    def update_price(self,yangi_narx):
        self.narx = yangi_narx
t = Phone("Iphone","Iphone 16 pro",700,2024)
t.update_price(800)
print(f"Telefon brendi: {t.brend}, Modeli: {t.model}, narxi:{t.narx} $, yili: {t.yil}")
