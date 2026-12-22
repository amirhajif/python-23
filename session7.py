# cars = {"benz","bmw","porsche","dodge","benz"}

# print(cars)

# print(type(cars))

# print(cars[1])

# for car in cars:
#     print(car)

# cars.add("Prado")
# print(cars)

# remove
# cars.remove("porsche-911")
# print(cars)

# discard
# cars.discard("benz-cls")
# print(cars)


# cars = {"benz","bmw","porsche","dodge","benz"}
# carsale_cars = {"bmw","dodge","Nissan","supra","G-class"}

# cars.update(carsale_cars)
# print(cars)

# all_cars = cars.union(carsale_cars)
# print(all_cars)

# same_cars = cars.intersection(carsale_cars)
# print(same_cars)

# symmetrics = cars.symmetric_difference(carsale_cars)
# print(symmetrics)



# definition
def show_hello():
    print("hello")
# call
# show_hello()

def multiply_five(n):
    print(n*5)

# multiply_five(10)

# n = int(input("please enter n: "))
# multiply_five(n)


# 10*a+6*b
def calculate(a,b):
    print(10 * a + 6 * b)

# calculate(10,5)

# name , gender ---> welcome mr name / welcome mrs name
def introduce(name,gender):
    if gender == "male":
        print(f"welcome mr {name}")
    else:
        print(f"welcome mrs {name}")

# factoriel
def factoriel(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact * i
    
    print(fact)
    

factoriel(5)
