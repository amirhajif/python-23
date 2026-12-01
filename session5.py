# print(list(range(0,20)))

# for i in range(0,20):
#     print("hello")
    
# get a number --> show from 1 to number 
# number = int(input("please enter number: "))
# # end
# for i in range(1,number+1):
#     print(i)

# for i in range(1,20,2):
#     print(i)

# get a number from user
# maghsol alie haye an ra namayesh dahim

# 12
# 1 , 2,3,4, 6
# number = int(input("please enter number: "))
# for i in range(1,number+1):
#     if number % i ==0:
#         print(i)
        
# number = int(input("please enter number: "))
# sum=0
# for i in range(1,number+1):
#     if number % i ==0 and i%2==0:
#         sum = sum + i
        
# print(sum)

# number = int(input("please enter number: "))
# sum_even=0
# sum_odd = 0
# for i in range(1,number+1):
#     if number % i ==0 and i%2==0:
#         sum_even = sum_even + i
#     if number % i ==0 and i%2==1:
#         sum_odd = sum_odd + i
        
# print(sum_even)
# print(sum_odd)


# یک عدد از کاربر دریافت و فاکتوریل آن را نمایش دهید
# 5 ---> 1 .... 5 --> 1*2*3*4*5


# number = int(input("please enter number: "))
# fact = 1
# for i in range(1,number+1):
#     fact = fact*i
    
# print(fact)


# for i in range(1,10):
#     if i==6:
#         break
#     print(i)
    
# for i in range(1,10):
#     if i==6:
#         continue
#     print(i)

# for i in range(0,10):
#     print("hello")


# i=0
# while i<10:
#     print("hello")
#     i=i+1



# number = int(input("please enter number: "))
# for i in range(1,number+1):
#     if number % i ==0:
#         print(i)
        
        
number = int(input("please enter number: "))

i=1
while i<number+1:
    if number%i==0:
        print(i)
    i=i+1
        
