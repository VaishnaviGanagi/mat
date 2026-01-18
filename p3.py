try:
    a=int(input("Enter first number:"))
    b=int(input("Enter second number:"))
    print(f"Before:a={a},b={b}")
    a,b=b,a
    print(f"After:a={a},b={b}")
except ValueError:
    print("Enter valid integer")