def kamel(n):
    sum=0
    for i in range(1,n):
        if n%i==0:
            sum = sum + i
    if sum == n:
        print("kamel")
    else:
        print("not-kamel")   
        

# kamel(6)
# kamel(7)

# Students:Peyman - Mokhtari
