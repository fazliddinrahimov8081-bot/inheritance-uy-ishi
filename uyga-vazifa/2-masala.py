class Restoran:
    def __init__(self,i,m):
        self.ish_vaqti = i
        self.menyu = m
    def add_food(self,y):       
            if y not in self.menyu:
              self.menyu.append(y)
            else: print ("Menyuda bu taom bor")
        
    def get_work_time(self):
        return self.ish_vaqti
r = Restoran("8:00 dan , 18:00 gacha",[" Osh", "Shashlik", "Baliq", "Norin", "Tandir_go'sht"])
r.add_food("Shorva")
r.get_work_time()
print(f"ish vaqti: {r.ish_vaqti}, Menyu:{r.menyu}")