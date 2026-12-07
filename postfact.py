def factorial(n):
    if n > 0:
        fact = 1
        for i in range(1, n + 1):
            fact = fact * i
        print("Factorial =", fact)
    else:
        print("enter a positive integer")


num = int(input("enter a number: "))
factorial(num)            
            