number_1 = int(input("Podaj 1. liczbę: "))
number_2 = int(input("Podaj 2. liczbę: "))

operation = int(input("Podaj operację (+, -, *, /)"))

if operation == "+":
    print(number_1 + number_2)
elif operation == "-":
    print(number_1 - number_2)
else:
    print("Nieprawidłowa operacja")