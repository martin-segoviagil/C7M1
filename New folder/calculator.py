
def suma(a,b):
    addition = a + b
    return(addition)
def resta(a,b):
    subtraction = a - b
    return(subtraction)
def multiplicacion(a,b):
    multiplication = a * b
    return(multiplication)
def division(a,b):
    division = a / b
    return(division)
def ttpo(a,b):
    ttpo = a ** b
    return(ttpo)
def wnd(a,b):
    wnd = a // b
    return wnd
def modulo(a,b):
    modulo = a % b
    return modulo


#write a program to create a simple calculator that asks the user for 2 numbers and use those 2 can perform basic arithmetic operations like addition, subtraction, multiplication, and division.def add(x, y):
"""
1. Addition
2. Subtraction
3. Multiplication
4. Division
5.to the power of
6. whole number division
7. Modulo
8. out
"""

a = int(input("whats the first number you want me to use: "))
b = int(input("whats the second nubmer u want me to  use: "))

menu = """
1. Addition
2. Subtraction 
3. Multiplication
4. Division
5. to the power of
6. whole number division
7. Modulo
8. leave
"""
print(menu)

opcion = 0
while opcion != 8:
    opcion = int(input("Pick what you would like me to do with these numbers: "))     
    if opcion == 1:
        print(suma(a,b))
    elif opcion == 2:
        print(resta(a,b))
    elif opcion == 3:
        print(multiplicacion(a,b))
    elif opcion == 4:
        print(division(a,b))
    elif opcion == 5:
        print(ttpo(a,b))
    elif opcion == 6:
        print(wnd(a,b))
    elif opcion == 7:
        print(modulo(a,b))
    elif opcion == 8:
        print("Thank you for using the best calculator in the world good bye")
        break
    else:
        print("that is not a valid opcion ")