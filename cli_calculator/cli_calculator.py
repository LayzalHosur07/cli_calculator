#!/usr/bin/env python3
from math import sqrt, factorial
import sys

def get_number(prompt):
    while True:
        try:
            value = input(prompt).strip()
            if value.lower() in ("q", "quit", "exit"):
                raise KeyboardInterrupt
            if "." in value:
                return float(value)
            return int(value)
        except ValueError:
            print("That's not a valid number. Try again or type 'q' to quit.")
        except KeyboardInterrupt:
            raise

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
def power(a, b): return a ** b
def mod(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot modulo by zero.")
    return a % b
def square_root(a):
    if a < 0:
        raise ValueError("Cannot take square root of a negative number.")
    return sqrt(a)
def factorial_int(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("Factorial is defined for non-negative integers only.")
    return factorial(n)

OPERATIONS = {
    "1": ("Addition", add, 2),
    "2": ("Subtraction", subtract, 2),
    "3": ("Multiplication", multiply, 2),
    "4": ("Division", divide, 2),
    "5": ("Power (a^b)", power, 2),
    "6": ("Modulo", mod, 2),
    "7": ("Square root", square_root, 1),
    "8": ("Factorial", factorial_int, 1),
}

def print_menu():
    print("\n=== Simple CLI Calculator ===")
    for key in sorted(OPERATIONS.keys(), key=int):
        print(f"{key}. {OPERATIONS[key][0]}")
    print("9. Show history")
    print("0. Exit")

def main():
    history = []
    while True:
        try:
            print_menu()
            choice = input("Choose an option (0-9): ").strip()
            if choice in ("0", "exit", "q", "quit"):
                print("Goodbye — keep practicing! 👋")
                break
            if choice == "9":
                if not history:
                    print("No calculations yet. Try one!")
                else:
                    print("\n--- History ---")
                    for i, (expr, res) in enumerate(history, 1):
                        print(f"{i}. {expr} = {res}")
                continue
            if choice not in OPERATIONS:
                print("Invalid option. Enter a number from 0 to 9.")
                continue
            name, func, arity = OPERATIONS[choice]
            if arity == 2:
                a = get_number("Enter the first number: ")
                b = get_number("Enter the second number: ")
                try:
                    result = func(a, b)
                except Exception as e:
                    print("Error:", e)
                    continue
                expr = f"{a} {name} {b}"
            else:
                a = get_number("Enter the number: ")
                try:
                    result = func(a)
                except Exception as e:
                    print("Error:", e)
                    continue
                expr = f"{name}({a})"
            if isinstance(result, float) and result.is_integer():
                display_result = int(result)
            else:
                display_result = result
            print(f"Result: {display_result}")
            history.append((expr, display_result))
        except KeyboardInterrupt:
            print("\nInterrupted by user. Exiting...")
            break
        except EOFError:
            print("\nInput closed. Exiting...")
            break

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("An unexpected error occurred:", e)
        sys.exit(1)
