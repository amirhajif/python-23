# E1
# names = ["mohammad", "ali", "ahmad", "reza", "keyvan"]

# longest = names[0]

# for name in names:
#     if len(name) > len(longest):
#         longest = name

# print(longest)


# names = ["mohamad","ali","ahmad","reza","keyvan"]

# longest_name = max(names,key = len)

# print(longest_name)


# E2
# a = [2, 5, 7]
# b = [3, 6, 4]
# if sum(a) > sum(b):
#     print(a[::-1])
# else:
#     print(b[::-1])

# E3
# numbers = [1, 2, 3, 2, 1]

# new_list = numbers.copy()
# new_list.reverse()

# if numbers == new_list:
#     print("Yes")
# else:
#     print("No")
    
    
# numbers = [1, 2, 3, 4, 5, 6]

# if numbers == numbers[::-1]:
#     print("Equal")
# else:
#     print("Not Equal")


# E4
# letter = input("please enter your letter: ")
# if letter.lower() in ["a","e","i","u","o"]:
#     print("that is vowels")
# else:
#     print("that is not vowels")
    
    
# letter = input("Enter a letter: ")

# letter = letter.lower()

# if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
#     print("Yes")
# else:
#     print("No")
    

# letter = input("Enter an English letter: ")

# if letter.lower() in "aeiou":
#     print("yes")
# else:
#     print("no")



# E5

# students_card = input("Do you have a student card? ")
# name = input("Enter your name: ")
# password = input("Enter your password: ")

# allowed_names = ["amir", "ali", "ahmad", "reza"]
# public_passwords = ["guest", "temp"]

# if students_card == "yes" and name in allowed_names and password in public_passwords:
#     print("Entry allowed")
# else:
#     print("Entry denied")


# E6

# grade=int(input("pls enter your grade:"))
# field=input("pls enter your field:")

# if (field=="medicine" or field=="engineering") and grade>18:
#     print("takhasosi")
# elif field=="Literature" and grade>16:
#     print("farhangi")
# else:
#     print("azad")
    
    

# E7
# email = input("enter your email: ")
# password = input("enter your password: ")
# usarname = input("enter your username: ")

# blocked_usars = ["alireza", "saeed", "hamid"]  

# errors = []


# if "@" not in email:
#     errors.append("email is invalid")

# if len(password) < 6:
#     errors.append("password is invalid")


# if usarname in blocked_usars:
#     errors.append("blocked")


# if len(errors) == 0:
#     print("login")

# else:
#     print("failed")
#     for error in errors:
#         print(error)


# email = input("Enter your email: ")
# password = input("Enter your password: ")
# username = input("Enter your username: ")

# blocked_users = ["reza", "ahmad"]

# if "@" not in email:
#     print(" @ is missing")

# if len(password) < 6:
#     print(" must be at least 6 characters")

# if username in blocked_users:
#     print(" username is blocked")

# if ("@" in email) and (len(password) >= 6) and (username not in blocked_users):
#     print("ok welcome")


blockedusername = ["amir","mohammad"]

email = input("please enter your email: ")
password = (input("please enter your password: "))
username = input(" please enter your username: ")

if "@" in email and  len(password) >=6 and username not in blockedusername:
    print("you can pass")
    
else:
    if "@" not in email:
        print("your email not correct")
    if len (password) <6:
        print("your password must be at least 6 characters ")
    if username in blockedusername:
        print("your user name is blocked")
    






