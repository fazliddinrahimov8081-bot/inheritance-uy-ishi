
class User:
    def __init__(self, name, username):
        
        self.name = name
        self.username = username
    
        self.followers = ["Ali", "Dilshod"]
   
        self.following = []

  
    def follow(self, username):
        if username not in self.following:
            self.following.append(username)
            print(f"{self.username} {username} ni kuzatishni boshladi.")
        else:
            print(f"{username} allaqachon kuzatilmoqda.")

   
    def unfollow(self, username):
        if username in self.following:
            self.following.remove(username)
            print(f"{self.username} {username} ni kuzatishni to'xtatdi.")
        else:
            print(f"{username} topilmadi! Kuzatilmayapti.")

    
    def remove_follower(self, username):
        if username in self.followers:
            self.followers.remove(username)
            print(f"{username} sizning kuzatuvchilaringizdan olib tashlandi.")
        else:
            print(f"{username} sizning kuzatuvchilaringizda yo'q.")

    def show_profile(self):
        print(f"Foydalanuvchi: {self.name} (@{self.username})")
        print(f"Followers: {self.followers}")
        print(f"Following: {self.following}")


f = User("Jahongir", "jahongir12")

f.follow("Ali")
f.follow("Vali")
f.unfollow("Ali")

f.remove_follower("Dilshod")

f.show_profile()
