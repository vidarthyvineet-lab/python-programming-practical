# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 2 - Python Collections, Modules & Functions
# Question Number: 2.2

from functools import reduce

operation_count = 0  # global scope: updated by each main operation


def record_operation():
    global operation_count
    operation_count += 1


def fibonacci(n):
    record_operation()
    if n < 0:
        raise ValueError("n must be zero or greater")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    record_operation()
    if n < 0:
        raise ValueError("factorial is not defined for negative integers")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    record_operation()
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def recursive_binary_search(values, target, low=0, high=None):
    record_operation()
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)


def greet_user(name="Student", message="Welcome to the toolkit"):
    """Demonstrates default arguments and keyword arguments."""
    record_operation()
    return f"{message}, {name}!"


def demonstrate_scope():
    local_note = "local variable exists only inside demonstrate_scope()"
    record_operation()
    return local_note, operation_count


def parse_number_list(raw):
    return [float(part.strip()) for part in raw.split(",") if part.strip()]


def run_pipeline(numbers, discount_rate=0.10):
    clean_numbers = list(filter(lambda value: value >= 0, numbers))
    even_numbers = list(filter(lambda value: value % 2 == 0, clean_numbers))
    discounted_values = list(map(lambda value: round(value * (1 - discount_rate), 2), clean_numbers))
    squared_values = list(map(lambda value: round(value ** 2, 2), even_numbers))
    return clean_numbers, even_numbers, discounted_values, squared_values


def main():
    print("FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT")
    while True:
        print("\n1. Recursive Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Scope/arguments demo  6. Data pipeline  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                n = int(input("Enter n (0-30 recommended): "))
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("Enter a non-negative integer: "))
                print(f"{n}! = {factorial(n)}")
            elif choice == "3":
                values = parse_number_list(input("Enter numbers separated by commas: "))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(parse_number_list(input("Enter sorted numbers separated by commas: ")))
                target = float(input("Target value: "))
                print("Index:", recursive_binary_search(values, target))
            elif choice == "5":
                print(greet_user())
                print(greet_user(name="Vineet", message="Good day"))
                local_note, total = demonstrate_scope()
                print("Local scope:", local_note)
                print("Global operation_count:", total)
            elif choice == "6":
                values = parse_number_list(input("Enter numbers separated by commas: "))
                clean, evens, discounted, squared = run_pipeline(values)
                print("Cleaned (negative values removed):", clean)
                print("Even values:", evens)
                print("Discounted values (10% off):", discounted)
                print("Squared even values:", squared)
            elif choice == "0":
                print("Total operations executed:", operation_count)
                print("Exiting toolkit.")
                break
            else:
                print("Invalid choice. Please choose again.")
        except (ValueError, OverflowError) as error:
            print("Input/processing error:", error)


if __name__ == "__main__":
    main()
