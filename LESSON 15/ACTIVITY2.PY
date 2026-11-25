try:
    num = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num / num2
    print("The result is:", result)
except zeroDivisionError:
    print("Error: Enter a valid whole number.")
except:
    print("Wrong input.")
else:
    print("No exceptions.")
finally:
    print("This will execute no matter what.")
