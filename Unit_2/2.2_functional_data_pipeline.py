# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 2
# Question    : 2.2

import sys

TOTAL_OPERATIONS = 0

def record_operation():
    global TOTAL_OPERATIONS
    TOTAL_OPERATIONS += 1

def fibonacci(number):
    if number < 0:
        raise ValueError("Fibonacci is not defined for negative numbers.")
    if number < 2:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)

def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if values[middle] < target:
        return recursive_binary_search(values, target, middle + 1, high)
    return recursive_binary_search(values, target, low, middle - 1)

def default_keyword_demo(first, second=10, *, label="sum", scale=1):
    if label == "sum":
        result = (first + second) * scale
    elif label == "difference":
        result = (first - second) * scale
    elif label == "product":
        result = (first * second) * scale
    else:
        raise ValueError("label must be sum, difference, or product")
    return f"{label}({first:g}, {second:g}) x {scale:g} = {result:g}"

def scope_demo():
    global TOTAL_OPERATIONS
    local_operations = 1
    TOTAL_OPERATIONS += local_operations
    print("\nInside scope_demo():")
    print(f"  local_operations (local scope)       = {local_operations}")
    print(f"  TOTAL_OPERATIONS (global scope)     = {TOTAL_OPERATIONS}")
    return local_operations

def transform_pipeline(values):
    cleaned = list(filter(lambda value: value >= 0, values))
    evens = list(filter(lambda value: value % 2 == 0, cleaned))
    discounted = list(map(lambda value: round(value * 0.90, 2), evens))
    squared = list(map(lambda value: round(value * value, 2), evens))
    return {
        "cleaned": cleaned,
        "evens": evens,
        "discounted": discounted,
        "squared": squared,
    }

def parse_numbers(raw):
    parts = [part for part in raw.replace(",", " ").split() if part]
    if not parts:
        raise ValueError("Please enter at least one number.")
    numbers = []
    for part in parts:
        try:
            numbers.append(float(part))
        except ValueError as exc:
            raise ValueError(f"'{part}' is not a valid number.") from exc
    return numbers

def read_int(prompt, minimum, maximum):
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and minimum <= int(raw) <= maximum:
            return int(raw)
        print(f"Enter a whole number from {minimum} to {maximum}.")

def read_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")

def run_fibonacci():
    count = read_int("How many Fibonacci terms (1-30)? ", 1, 30)
    record_operation()
    sequence = [fibonacci(index) for index in range(count)]
    print(f"First {count} Fibonacci terms: {sequence}")

def run_factorial():
    number = read_int("Enter a non-negative integer (0-100): ", 0, 100)
    record_operation()
    print(f"{number}! = {factorial(number)}")

def run_recursive_sum():
    try:
        values = parse_numbers(input("Enter numbers separated by spaces or commas: "))
    except ValueError as exc:
        print(f"Error: {exc}")
        return
    record_operation()
    print(f"Recursive list sum = {recursive_sum(values):g}")

def run_binary_search():
    try:
        values = sorted(
            parse_numbers(input("Enter numbers separated by spaces or commas: "))
        )
    except ValueError as exc:
        print(f"Error: {exc}")
        return
    target = read_number("Target value to find: ")
    record_operation()
    index = recursive_binary_search(values, target)
    if index == -1:
        print(f"{target:g} was not found in {values}.")
    else:
        print(f"{target:g} found at index {index} in sorted list {values}.")

def run_argument_demo():
    print("\nDefault and keyword argument demonstration:")
    print(" ", default_keyword_demo(10))
    print(" ", default_keyword_demo(10, 20))
    print(" ", default_keyword_demo(10, 20, label="difference", scale=2))
    record_operation()

def run_scope_demo():
    scope_demo()
    print(f"After the call, global TOTAL_OPERATIONS = {TOTAL_OPERATIONS}")

def run_pipeline():
    try:
        values = parse_numbers(input("Enter numbers separated by spaces or commas: "))
    except ValueError as exc:
        print(f"Error: {exc}")
        return
    record_operation()
    result = transform_pipeline(values)
    print(f"\nOriginal list       : {values}")
    print(f"After removing < 0  : {result['cleaned']}")
    print(f"Even numbers only   : {result['evens']}")
    print(f"10% discount via map: {result['discounted']}")
    print(f"Squared via map     : {result['squared']}")

def print_menu():
    print(
        """
================ FUNCTIONAL TOOLKIT ================
1. Recursive Fibonacci sequence
2. Recursive factorial
3. Recursive list sum
4. Recursive binary search
5. Default and keyword arguments demo
6. Local vs global scope demo
7. Filter/map data pipeline
8. Show total operations executed
0. Exit
====================================================
"""
    )

def run_demo():
    print("[DEMO MODE] Running the recursive and functional utilities with sample data.")
    print(f"First 10 Fibonacci terms: {[fibonacci(i) for i in range(10)]}")
    record_operation()
    print(f"6! = {factorial(6)}")
    record_operation()
    print(f"Recursive sum of [4, 7, 2, 9] = {recursive_sum([4, 7, 2, 9]):g}")
    record_operation()
    sorted_values = [2, 4, 7, 9, 12, 18]
    print(
        f"Binary search for 12 in {sorted_values}: "
        f"index {recursive_binary_search(sorted_values, 12)}"
    )
    record_operation()
    run_argument_demo()
    run_scope_demo()
    result = transform_pipeline([-4, 3, 10, -1, 8, 7, 0, 12])
    print("\nFilter/map pipeline on [-4, 3, 10, -1, 8, 7, 0, 12]")
    print(f"  Cleaned  : {result['cleaned']}")
    print(f"  Evens    : {result['evens']}")
    print(f"  Discount : {result['discounted']}")
    print(f"  Squares  : {result['squared']}")
    record_operation()
    print(f"\nTotal operations executed: {TOTAL_OPERATIONS}")

def main():
    if "--demo" in sys.argv:
        run_demo()
        return

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            run_fibonacci()
        elif choice == "2":
            run_factorial()
        elif choice == "3":
            run_recursive_sum()
        elif choice == "4":
            run_binary_search()
        elif choice == "5":
            run_argument_demo()
        elif choice == "6":
            run_scope_demo()
        elif choice == "7":
            run_pipeline()
        elif choice == "8":
            print(f"Total operations executed: {TOTAL_OPERATIONS}")
        elif choice == "0":
            print(f"Goodbye. Total operations executed: {TOTAL_OPERATIONS}")
            break
        else:
            print("Invalid choice. Enter a number from 0 to 8.")

if __name__ == "__main__":
    main()
