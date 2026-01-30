import random
import string
print("welcome to password generator")
def password_generator() :
    len =  int(input("choose the length of your password!!"))
    chars = string.ascii_letters + string.digits + string.punctuation
    password = "" .join(random.choice(chars) for _ in range(len))
    print("generated password", password)

password_generator() 

