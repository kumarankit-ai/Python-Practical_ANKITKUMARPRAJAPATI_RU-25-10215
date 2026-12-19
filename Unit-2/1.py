# Ankit Kumar Prajapati
# ERP - RU-25-10215

counter = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(n):
    if n <= 0:
        return 0
    return n + recursive_sum(n - 1)

def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)

def greet(name="Student"):
    print("Hello,", name)

def increase_counter():
    global counter
    counter += 1
    print("Counter:", counter)

while True:
    print("\n--- Recursive Toolkit ---")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Natural Numbers")
    print("4. Binary Search")
    print("5. Default Argument Function")
    print("6. Global Counter")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == "2":
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == "3":
        n = int(input("Enter number: "))
        print("Sum:", recursive_sum(n))

    elif choice == "4":
        arr = list(map(int, input("Enter sorted numbers: ").split()))
        key = int(input("Enter value to search: "))
        result = binary_search(arr, key, 0, len(arr) - 1)
        print("Element found at index:", result if result != -1 else "Not Found")

    elif choice == "5":
        name = input("Enter name (press Enter for default): ")
        greet(name if name else "Student")

    elif choice == "6":
        increase_counter()

    elif choice == "7":
        break

    else:
        print("Invalid Choice!")