# exercise 2
# in this exercise user try to unlock the password within three attempts if he doesn't able to unlock it will lock.
comp_pass="was123"
i=1
print("you have only three attempts to unlock your pc")
for i in range(3):
    
    user_pass=input("enter you password : ")
    if user_pass==comp_pass:
        print("welcome to your pc")
        break
    elif (i!=3):
        continue
    else:
     print("account is locked")
       
