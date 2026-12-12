
def add(numbers):
    result = 0
    for num in numbers:
        result += num
    return result


def subtract(numbers):
    result = numbers[0]
    for num in numbers[1:]:
        result -= num
    return result


def multiply(numbers):
    result = 1
    for num in numbers:
        result *= num
    return result


def divide(numbers):
    result = numbers[0]

    for num in numbers[1:]:
        if num == 0:
            return "Error: Cannot divide by zero"
        result /= num

    return result


def calculator():
    while True:
        print("\n========== CALCULATOR ==========")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "5":
            print("Thank you for using Calculator!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Try again.")
            continue

        try:
            count = int(input("How many numbers? "))

            if count < 1:
                print("Enter at least one number.")
                continue

            numbers = []

            for i in range(count):
                num = float(input("Enter number " + str(i + 1) + ": "))
                numbers.append(num)

        except ValueError:
            print("Invalid input! Enter valid numbers.")
            continue

        if choice == "1":
            result = add(numbers)

        elif choice == "2":
            result = subtract(numbers)

        elif choice == "3":
            result = multiply(numbers)

        else:
            result = divide(numbers)

        print("\nResult:", result)


if __name__ == "__main__":
    calculator()
