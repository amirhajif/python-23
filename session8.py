# def introduce(name="amir",age=25,city="babol"):
#     print(f"hello my name is {name} {age} year`s old and from {city}")
    
# introduce(25,"amir","babol")
# key-word argumant
# introduce(age = 25,name = "amir",city = "babol")

# default value
# introduce("amir",25)
# introduce(age=26)


def m5(n):
    print(n*5)
# print(m5(10))

def multiply_five(n):
    return n*5

# get a number and check if even return true other return false
# print(multiply_five(10))

# 1
# result = multiply_five(10)
# print(result)

# 2
# print(multiply_five(10))

# def is_even(n):
#     if n%2==0:
#         return True
#     else:
#         return False

def is_even(n):
    return n%2==0

n = int(input("please enter number: "))
if is_even(n):
    print("the number is even")
else:
    print("the number is odd")



# n = int(input("please enter number: "))
# result = is_even(n)
# if result == True:
#     print("the number is even")
# else:
#     print("the number is odd")






