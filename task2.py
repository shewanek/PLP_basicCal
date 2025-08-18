# Task 1: List of integers and sum
numbers = input("Enter integers separated by spaces: ").split()
numbers = [int(num) for num in numbers]
print(f"Sum of the integers: {sum(numbers)}\n")

# Task 2: Tuple of favorite books
books = ("The Alchemist", "1984", "Sapiens", "Atomic Habits", "Clean Code")
print("My favorite books:")
for book in books:
    print(book)
print()

# Task 3: Dictionary with user information
person = {}
person["name"] = input("Enter your name: ")
person["age"] = int(input("Enter your age: "))
person["favorite_color"] = input("Enter your favorite color: ")
print("\nPerson dictionary:")
print(person)
print()

# Task 4: Two sets of integers and common elements
set1 = set(map(int, input("Enter integers for the first set (space separated): ").split()))
set2 = set(map(int, input("Enter integers for the second set (space separated): ").split()))
common = set1 & set2
print(f"Common elements in both sets: {common}\n")

# Task 5: Words with odd number of characters
words = ["python", "java", "javascript", "sql", "kotlin", "go"]
odd_words = [word for word in words if len(word) % 2 != 0]
print(f"Words with odd number of characters: {odd_words}")
