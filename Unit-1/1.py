# Ankit Kumar Prajapati
# ERP - RU-25-10215

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    for i in range(2, n + 1):
        while n % i == 0:
            factors.append(i)
            n //= i
    return factors

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd_lcm(a, b):
    gcd = math.gcd(a, b)
    lcm = abs(a * b) // gcd if gcd else 0
    return gcd, lcm

while True:
    print("\n--- Number Theory Menu ---")
    print("1. Check Prime Number")
    print("2. Find Prime Factors")
    print("3. Check Armstrong Number")
    print("4. Check Palindrome Number")
    print("5. Find GCD and LCM")
    print("6. Print Number Pattern")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter a number: "))
        print("Prime Number" if is_prime(n) else "Not a Prime Number")

    elif choice == "2":
        n = int(input("Enter a positive number: "))
        if n > 1:
            print("Prime Factors:", prime_factors(n))
        else:
            print("Enter a number greater than 1.")

    elif choice == "3":
        n = int(input("Enter a number: "))
        print("Armstrong Number" if is_armstrong(n) else "Not an Armstrong Number")

    elif choice == "4":
        n = int(input("Enter a number: "))
        print("Palindrome Number" if is_palindrome(n) else "Not a Palindrome Number")

    elif choice == "5":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        gcd, lcm = gcd_lcm(a, b)
        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == "6":
        rows = int(input("Enter number of rows: "))
        for i in range(1, rows + 1):
            print(" ".join(str(j) for j in range(1, i + 1)))

    elif choice == "7":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")