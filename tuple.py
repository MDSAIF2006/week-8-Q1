low=int(input("Enter the starting number:"))
high=int(input("Enter the ending number:"))
a=[(x,x**2) for x in range(low,high)]
print("Result of squaring:",a)
