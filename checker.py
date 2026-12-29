password = input("Enter password:")
score = 0  

if len(password)>=8:
    score = score + 1

if len(password)>=12:
    score = score + 1

for ch in password:
  if ch.isupper():
    score = score + 1
    break
 
for ch in password:
  if ch.islower():
    score = score + 1
    break

for ch in password:
   if ch.isdigit():
    score = score + 1
    break

special = '!@#$%^&*()'
for ch in password:
  if ch in special:
    score = score + 1
    break

if(score<=2):
    print("Weak")
elif(score<=5):
    print("Medium")
else:
    print("Strong")

print("Password length:",len(password))
print("Score of password is:", score)


