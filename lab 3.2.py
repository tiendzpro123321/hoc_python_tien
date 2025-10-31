import math

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

if a == 0:
    if b == 0:
        if c == 0:
            print("The equation has infinite solutions")
        else:
            print("The equation has no solution")
    else:
        x = -c / b
        print(f"The equation has one solution: x = {x}")
else:
    delta = (b**2) - (4 * a * c)

    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"The equation has two solutions: x1 = {x1} and x2= {x2}")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"The equation has one solution: x = {x}")
    else:
        print("The equation has no solution")