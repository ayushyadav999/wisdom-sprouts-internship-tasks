# 1. Write a Python program to reverse a number without converting it into a string.
def reverse_number(number):
    sign = -1 if number < 0 else 1
    number = abs(number)
    reversed_number = 0

    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    return sign * reversed_number


# 2. Write a program to check whether a number is a palindrome.
def is_number_palindrome(number):
    return number >= 0 and number == reverse_number(number)


# 3. Write a program to check whether a number is an Armstrong number.
def is_armstrong(number):
    if number < 0:
        return False

    digits = []
    temp = number

    if temp == 0:
        digits.append(0)

    while temp > 0:
        digits.append(temp % 10)
        temp //= 10

    power = len(digits)
    total = sum(digit ** power for digit in digits)
    return total == number


# 4. Write a program to find the factorial of a number using a loop.
def factorial_loop(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for value in range(2, number + 1):
        result *= value

    return result


# 5. Write a program to generate the Fibonacci series up to N terms.
def fibonacci_series(n):
    if n < 0:
        raise ValueError("Number of terms cannot be negative.")

    series = []
    first, second = 0, 1

    for _ in range(n):
        series.append(first)
        first, second = second, first + second

    return series


# 6. Write a program to check whether a number is prime.
def is_prime(number):
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


# 7. Write a program to print all prime numbers between 1 and 100.
def primes_between_1_and_100():
    return [number for number in range(1, 101) if is_prime(number)]


# 8. Write a program to find the GCD and LCM of two numbers.
def gcd_and_lcm(first, second):
    a, b = abs(first), abs(second)

    while b:
        a, b = b, a % b

    gcd = a
    lcm = 0 if first == 0 or second == 0 else abs(first * second) // gcd
    return gcd, lcm


# 9. Write a program to reverse a string without using slicing.
def reverse_string(value):
    reversed_value = ""

    for character in value:
        reversed_value = character + reversed_value

    return reversed_value


# 10. Write a program to check whether a string is a palindrome.
def is_string_palindrome(value):
    cleaned = "".join(character.lower() for character in value if character.isalnum())
    return cleaned == reverse_string(cleaned)


# 11. Write a program to count vowels, consonants, digits and special characters in a string.
def count_string_characters(value):
    vowels = 0
    consonants = 0
    digits = 0
    special = 0

    for character in value:
        if character.isalpha():
            if character.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1
        elif character.isdigit():
            digits += 1
        elif not character.isspace():
            special += 1

    return {
        "vowels": vowels,
        "consonants": consonants,
        "digits": digits,
        "special_characters": special
    }


# 12. Write a program to find the frequency of each character in a string.
def character_frequency(value):
    frequency = {}

    for character in value:
        frequency[character] = frequency.get(character, 0) + 1

    return frequency


# 13. Write a program to find the first non-repeating character in a string.
def first_non_repeating_character(value):
    frequency = character_frequency(value)

    for character in value:
        if frequency[character] == 1:
            return character

    return None


# 14. Write a program to remove duplicate characters from a string.
def remove_duplicate_characters(value):
    result = ""

    for character in value:
        if character not in result:
            result += character

    return result


# 15. Write a program to check whether two strings are anagrams.
def are_anagrams(first, second):
    first_clean = sorted(character.lower() for character in first if character.isalnum())
    second_clean = sorted(character.lower() for character in second if character.isalnum())
    return first_clean == second_clean


# 16. Write a program to find the longest word in a sentence.
def longest_word(sentence):
    words = sentence.split()

    if not words:
        return ""

    return max(words, key=len)


# 17. Find the second-largest element in a list without using sort().
def second_largest(numbers):
    largest = None
    second = None

    for number in numbers:
        if largest is None or number > largest:
            if number != largest:
                second = largest
            largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second


# 18. Remove duplicate elements from a list without using set().
def remove_list_duplicates(items):
    result = []

    for item in items:
        if item not in result:
            result.append(item)

    return result


# 19. Find the common elements between two lists.
def common_elements(first, second):
    result = []

    for item in first:
        if item in second and item not in result:
            result.append(item)

    return result


# 20. Move all zeros to the end of a list without changing the order of other elements.
def move_zeros_to_end(numbers):
    non_zero = [number for number in numbers if number != 0]
    zero_count = len(numbers) - len(non_zero)
    return non_zero + [0] * zero_count


# 21. Find the missing number in a list containing numbers from 1 to N.
def find_missing_number(numbers, n):
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(numbers)


# 22. Find the maximum difference between two elements where the larger element appears after the smaller element.
def maximum_difference(numbers):
    if len(numbers) < 2:
        return None

    minimum_value = numbers[0]
    best_difference = numbers[1] - numbers[0]

    for number in numbers[1:]:
        best_difference = max(best_difference, number - minimum_value)
        minimum_value = min(minimum_value, number)

    return best_difference


# 23. Rotate a list to the right by K positions.
def rotate_right(numbers, k):
    if not numbers:
        return []

    k %= len(numbers)
    if k == 0:
        return numbers[:]

    return numbers[-k:] + numbers[:-k]


# 24. Find all pairs in a list whose sum equals a given target.
def pairs_with_sum(numbers, target):
    pairs = []
    seen = set()
    used_pairs = set()

    for number in numbers:
        complement = target - number

        if complement in seen:
            pair = (min(number, complement), max(number, complement))
            if pair not in used_pairs:
                pairs.append(pair)
                used_pairs.add(pair)

        seen.add(number)

    return pairs


# 25. Write a program to count the frequency of each word in a paragraph.
def word_frequency(paragraph):
    frequency = {}

    for word in paragraph.lower().split():
        cleaned = word.strip(".,!?;:\"'()[]{}")
        if cleaned:
            frequency[cleaned] = frequency.get(cleaned, 0) + 1

    return frequency


# 26. Write a program to merge two dictionaries. If a key exists in both, add their values.
def merge_dictionaries(first, second):
    result = first.copy()

    for key, value in second.items():
        result[key] = result.get(key, 0) + value

    return result


# 27. Write a program to sort a dictionary based on its values.
def sort_dictionary_by_values(data):
    return dict(sorted(data.items(), key=lambda item: item[1]))


# 28. Given a list of student dictionaries containing name and marks, find the student with the highest marks.
def student_with_highest_marks(students):
    if not students:
        return None

    return max(students, key=lambda student: student["marks"])


# 29. Group words from a list based on their first character using a dictionary.
def group_words(words):
    groups = {}

    for word in words:
        if word:
            first_character = word[0].lower()
            groups.setdefault(first_character, []).append(word)

    return groups


# 30. Convert two lists into a dictionary, where the first list contains keys and the second contains values.
def lists_to_dictionary(keys, values):
    if len(keys) != len(values):
        raise ValueError("Both lists must have the same length.")

    return dict(zip(keys, values))


# 31. Write a recursive function to calculate the factorial of a number.
def factorial_recursive(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if number <= 1:
        return 1

    return number * factorial_recursive(number - 1)


# 32. Write a recursive function to find the sum of digits of a number.
def sum_of_digits(number):
    number = abs(number)

    if number < 10:
        return number

    return number % 10 + sum_of_digits(number // 10)


# 33. Implement your own map() function without using Python's built-in map().
def my_map(function, iterable):
    result = []

    for item in iterable:
        result.append(function(item))

    return result


# 34. Implement a function that accepts a list and returns a new list containing only even numbers.
def even_numbers(numbers):
    result = []

    for number in numbers:
        if number % 2 == 0:
            result.append(number)

    return result


# 35. Write a function to flatten a nested list.
def flatten_list(items):
    result = []

    for item in items:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)

    return result


# 36. Student Management System
def student_management_system():
    students = {}

    while True:
        print("\n1. Add student\n2. Display all students\n3. Search student by ID")
        print("4. Update student details\n5. Delete student\n6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            student_id = input("Enter student ID: ")
            if student_id in students:
                print("Student ID already exists.")
                continue

            name = input("Enter name: ")
            age = input("Enter age: ")
            course = input("Enter course: ")
            students[student_id] = {"name": name, "age": age, "course": course}
            print("Student added successfully.")

        elif choice == "2":
            if not students:
                print("No student records found.")
            for student_id, details in students.items():
                print(student_id, details)

        elif choice == "3":
            student_id = input("Enter student ID: ")
            if student_id in students:
                print(students[student_id])
            else:
                print("Student not found.")

        elif choice == "4":
            student_id = input("Enter student ID: ")
            if student_id not in students:
                print("Student not found.")
                continue

            name = input("Enter new name: ")
            age = input("Enter new age: ")
            course = input("Enter new course: ")
            students[student_id] = {"name": name, "age": age, "course": course}
            print("Student details updated.")

        elif choice == "5":
            student_id = input("Enter student ID: ")
            if student_id in students:
                del students[student_id]
                print("Student deleted.")
            else:
                print("Student not found.")

        elif choice == "6":
            break

        else:
            print("Invalid choice.")


# 37. Bank Account Management
def bank_account_management():
    account = None

    while True:
        print("\n1. Create account\n2. Deposit money\n3. Withdraw money")
        print("4. Check balance\n5. Display account details\n6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            if account is not None:
                print("An account already exists.")
                continue

            name = input("Enter account holder name: ")
            account_number = input("Enter account number: ")
            account = {"name": name, "number": account_number, "balance": 0.0}
            print("Account created successfully.")

        elif choice == "2":
            if account is None:
                print("Please create an account first.")
                continue

            amount = float(input("Enter deposit amount: "))
            if amount <= 0:
                print("Enter an amount greater than zero.")
            else:
                account["balance"] += amount
                print("Amount deposited successfully.")

        elif choice == "3":
            if account is None:
                print("Please create an account first.")
                continue

            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Enter an amount greater than zero.")
            elif amount > account["balance"]:
                print("Insufficient balance.")
            else:
                account["balance"] -= amount
                print("Amount withdrawn successfully.")

        elif choice == "4":
            if account is None:
                print("Please create an account first.")
            else:
                print("Current balance:", account["balance"])

        elif choice == "5":
            if account is None:
                print("Please create an account first.")
            else:
                print("Account holder:", account["name"])
                print("Account number:", account["number"])
                print("Balance:", account["balance"])

        elif choice == "6":
            break

        else:
            print("Invalid choice.")


# 38. Employee Salary Management
def employee_salary_management():
    employees = {}

    while True:
        print("\n1. Add employee\n2. Calculate and display salary\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            employee_id = input("Enter employee ID: ")
            if employee_id in employees:
                print("Employee ID already exists.")
                continue

            name = input("Enter employee name: ")
            basic_salary = float(input("Enter basic salary: "))
            hra = float(input("Enter HRA: "))
            allowance = float(input("Enter other allowances: "))
            employees[employee_id] = {
                "name": name,
                "basic": basic_salary,
                "hra": hra,
                "allowance": allowance
            }
            print("Employee added successfully.")

        elif choice == "2":
            employee_id = input("Enter employee ID: ")
            if employee_id not in employees:
                print("Employee not found.")
                continue

            employee = employees[employee_id]
            gross_salary = employee["basic"] + employee["hra"] + employee["allowance"]
            deductions = float(input("Enter total deductions: "))
            net_salary = gross_salary - deductions

            print("Employee:", employee["name"])
            print("Gross salary:", gross_salary)
            print("Deductions:", deductions)
            print("Net salary:", net_salary)

        elif choice == "3":
            break

        else:
            print("Invalid choice.")


# 39. Library Management System
def library_management_system():
    books = {}

    while True:
        print("\n1. Add book\n2. Display available books\n3. Issue a book")
        print("4. Return a book\n5. Search books by title\n6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter book ID: ")
            if book_id in books:
                print("Book ID already exists.")
                continue

            title = input("Enter book title: ")
            author = input("Enter author name: ")
            books[book_id] = {"title": title, "author": author, "available": True}
            print("Book added successfully.")

        elif choice == "2":
            available_books = [book for book in books.values() if book["available"]]
            if not available_books:
                print("No books are currently available.")
            for book in available_books:
                print(book)

        elif choice == "3":
            book_id = input("Enter book ID to issue: ")
            if book_id not in books:
                print("Book not found.")
            elif not books[book_id]["available"]:
                print("Book is already issued.")
            else:
                books[book_id]["available"] = False
                print("Book issued successfully.")

        elif choice == "4":
            book_id = input("Enter book ID to return: ")
            if book_id not in books:
                print("Book not found.")
            elif books[book_id]["available"]:
                print("This book has not been issued.")
            else:
                books[book_id]["available"] = True
                print("Book returned successfully.")

        elif choice == "5":
            title = input("Enter title to search: ").lower()
            matches = [
                book for book in books.values()
                if title in book["title"].lower()
            ]
            if matches:
                for book in matches:
                    print(book)
            else:
                print("No matching books found.")

        elif choice == "6":
            break

        else:
            print("Invalid choice.")


# 40. Task Management Application
def task_management_application():
    tasks = {}
    next_task_id = 1

    while True:
        print("\n1. Add task\n2. View all tasks\n3. Update task")
        print("4. Delete task\n5. Mark task as completed")
        print("6. Filter tasks\n7. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            description = input("Enter task: ")
            tasks[next_task_id] = {"description": description, "completed": False}
            print("Task added with ID:", next_task_id)
            next_task_id += 1

        elif choice == "2":
            if not tasks:
                print("No tasks found.")
            for task_id, task in tasks.items():
                status = "Completed" if task["completed"] else "Pending"
                print(task_id, task["description"], "-", status)

        elif choice == "3":
            task_id = input("Enter task ID: ")
            if not task_id.isdigit() or int(task_id) not in tasks:
                print("Task not found.")
            else:
                tasks[int(task_id)]["description"] = input("Enter updated task: ")
                print("Task updated.")

        elif choice == "4":
            task_id = input("Enter task ID: ")
            if not task_id.isdigit() or int(task_id) not in tasks:
                print("Task not found.")
            else:
                del tasks[int(task_id)]
                print("Task deleted.")

        elif choice == "5":
            task_id = input("Enter task ID: ")
            if not task_id.isdigit() or int(task_id) not in tasks:
                print("Task not found.")
            else:
                tasks[int(task_id)]["completed"] = True
                print("Task marked as completed.")

        elif choice == "6":
            status = input("Enter completed or pending: ").lower()
            if status not in ("completed", "pending"):
                print("Invalid status.")
                continue

            completed = status == "completed"
            for task_id, task in tasks.items():
                if task["completed"] == completed:
                    print(task_id, task["description"])

        elif choice == "7":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    print("Python Internship Assignment")
    print("Run questions 1-35 by calling their functions.")
    print("For questions 36-40, choose a console application:")
    print("36. Student Management System")
    print("37. Bank Account Management")
    print("38. Employee Salary Management")
    print("39. Library Management System")
    print("40. Task Management Application")

    selection = input("Enter application number (36-40), or press Enter to exit: ")

    applications = {
        "36": student_management_system,
        "37": bank_account_management,
        "38": employee_salary_management,
        "39": library_management_system,
        "40": task_management_application
    }

    if selection in applications:
        applications[selection]()
