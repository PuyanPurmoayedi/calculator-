print("Simple Python Calculator")
print("Operations: + - * /")
print("Type \"exit\" to quit")
print("-" * 20)

while True :
    ask = (input("che harketi mizani baby btw age begi exit barname tamoom mishe "))
    if ask == "exit":
        print("byeeee")
        break
    if ask not in ('+', '-', '*', '/'):
        print("Invalid operation, please try again.")
        continue
    if ask in ('+', '-', '*', '/'):   
        num1 = int (input("enter ur 1st num "))
        num2 = int (input("enter ur 2nd num "))

    if ask == '+':
        print(f"Result: {num1 + num2}")
    elif ask == '-':
        print(f"Result: {num1 - num2}")
    elif ask == '*':
        print(f"Result: {num1 * num2}")
    elif ask == '/':
        if num2 != 0:
            print(f"Result: {num1 / num2}")