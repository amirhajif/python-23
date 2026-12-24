# Q1
# while True:
#     password = input("Enter password: ")

#     if len(password) > 8 and "@" in password:
#         break
#     else:
#         print(" not login")

# print("password saved")

# Q2
# secret = 18
# count = 0

# while True:
#     guess = int(input("Enter number: "))
#     count = count + 1

#     if guess > secret:
#         print("Number is smaller")
#     elif guess < secret:
#         print("Number is bigger")
#     else:
#         print("Correct!")
#         break

# print("Your attempts:", count)


# Q3
# while True:
#     # print("1. Sum")
#     # print("2. Subtraction")
#     # print("3. Exit")

#     # choice = int(input("Choose: "))

#     choice = int(input("""
# 1. Sum
# 2. Subtraction
# 3. Exit
# please enter choice: """))


#     if choice == 1:
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         print("Answer:", a + b)

#     elif choice == 2:
#         a = int(input("Enter first number: "))
#         b = int(input("Enter second number: "))
#         print("Answer:", a - b)

#     elif choice == 3:
#         print("Goodbye!")
#         break

# Q4

# sum=0
# while True:
#     number=int(input("plese enter number : "))
#     if number<0:
#         break
#     sum=sum+number

# print(" sum ",sum)


# Q5
num = int(input("Enter number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print(reverse)








    
    







