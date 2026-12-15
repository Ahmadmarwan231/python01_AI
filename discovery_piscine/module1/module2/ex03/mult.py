number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

theMulti = number1 * number2
print(number1, "x", number2, "=", theMulti)

if theMulti > 0:
    print("The multiplication is positive.")
elif theMulti < 0:
    print("The multiplication is negative.")
else:
    print("The multiplication is zero.")