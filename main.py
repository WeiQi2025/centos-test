import random
import string

print("Password Generator")
length = int(input("Enter length:"))

chars = string.ascii_letters + string.digits + "!@#$%^&*"
passsword = ""

password = "".join(random.choice(chars) for i in range(length))

print("Your password is:" + password)
print("Done!")
