# ============================================================
# PYTHON LEARNING PROGRAM - ITCS102
# Author: Kyla Aguilo
# Student Number: 026A-14509
#
# A beginner-friendly collection of Python activities.
# ============================================================

def pause():
    input("\nPress Enter to continue...")


def heading(title):
    print("\n" + "=" * 45)
    print(title)
    print("=" * 45)


# ---------------- A. BASICS AND STRINGS ----------------

def hello_world():
    while True:
        heading("1. HELLO WORLD")
        print("1. Display a greeting")
        print("2. Make your own greeting")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            print("Hello, World!")
            print("Welcome to my Python program!")
        elif choice == "2":
            name = input("What is your name? ")
            print("Hello, " + name + "! Welcome!")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def data_types():
    while True:
        heading("2. DATA TYPES")
        print("1. Show examples")
        print("2. Enter your own information")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            name = "Kyla"
            age = 19
            height = 1.50
            is_student = True
            print("Name:", name, "- String")
            print("Age:", age, "- Integer")
            print("Height:", height, "- Float")
            print("Student:", is_student, "- Boolean")
        elif choice == "2":
            name = input("Enter your name: ")
            age = int(input("Enter your age: "))
            print("Name:", name)
            print("Age:", age)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def escape_sequences():
    while True:
        heading("3. ESCAPE SEQUENCES")
        print("1. Show examples")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            print("This is the first line\nThis is the second line")
            print("Name:\tKyla")
            print("I like the \"Python\" language.")
            print("Folder: C:\\Python")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def eval_type():
    while True:
        heading("4. INPUT AND TYPE")
        print("1. Add five to a number")
        print("2. Show the type of a value")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            number = int(input("Enter a whole number: "))
            print("Answer:", number + 5)
        elif choice == "2":
            word = input("Enter a word: ")
            number = int(input("Enter a whole number: "))
            print("The first value is text.")
            print("The second value is a number.")
            print("Type of word:", type(word))
            print("Type of number:", type(number))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def string_input():
    while True:
        heading("5. STRING CONCATENATION AND INPUT")
        print("1. Show example")
        print("2. Create your own introduction")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            first = "Good"
            second = "Morning"
            message = first + " " + second
            print(message)
        elif choice == "2":
            name = input("Name: ")
            hobby = input("Favorite hobby: ")
            print("Hi! My name is " + name + ".")
            print("My favorite hobby is " + hobby + ".")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def ascii_art():
    while True:
        heading("6. ASCII ART")
        print("1. Show a star")
        print("2. Make a box with your name")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            print("       *")
            print("      ***")
            print("     *****")
            print("    *******")
            print("       *")
        elif choice == "2":
            name = input("Enter your name: ")
            print("+" + "-" * (len(name) + 4) + "+")
            print("|  " + name + "  |")
            print("+" + "-" * (len(name) + 4) + "+")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- B. OPERATORS ----------------

def arithmetic():
    while True:
        heading("7. ARITHMETIC OPERATORS")
        print("1. Use sample numbers")
        print("2. Enter your own numbers")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1" or choice == "2":
            if choice == "1":
                a = 20
                b = 5
            else:
                a = float(input("First number: "))
                b = float(input("Second number: "))

            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)
            if b != 0:
                print("Division:", a / b)
                print("Remainder:", a % b)
            else:
                print("Cannot divide by zero.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def compound_assignment():
    while True:
        heading("8. COMPOUND ASSIGNMENT")
        print("1. Show examples")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            total = 10
            print("Starting value:", total)
            total += 5
            print("After total += 5:", total)
            total -= 3
            print("After total -= 3:", total)
            total *= 2
            print("After total *= 2:", total)
            total /= 4
            print("After total /= 4:", total)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def relational():
    while True:
        heading("9. RELATIONAL OPERATORS")
        print("1. Compare two numbers")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            a = int(input("First number: "))
            b = int(input("Second number: "))
            print(a, ">", b, "=", a > b)
            print(a, "<", b, "=", a < b)
            print(a, "==", b, "=", a == b)
            print(a, "!=", b, "=", a != b)
            print(a, ">=", b, "=", a >= b)
            print(a, "<=", b, "=", a <= b)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def logical():
    while True:
        heading("10. LOGICAL OPERATORS")
        print("1. AND example")
        print("2. OR example")
        print("3. NOT example")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            age = int(input("Enter your age: "))
            print("Can enter (18 or older):", age >= 18 and age <= 60)
        elif choice == "2":
            answer = input("Do you have an ID? (yes/no): ")
            print("You may enter:", answer == "yes" or answer == "YES")
        elif choice == "3":
            is_raining = input("Is it raining? (yes/no): ")
            print("Is it NOT raining:", not (is_raining == "yes"))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def money_breakdown():
    while True:
        heading("11. MONEY BREAKDOWN")
        print("1. Break down an amount")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            amount = int(input("Enter amount in pesos: "))
            if amount < 0:
                print("Please enter a positive amount.")
            else:
                bills = [1000, 500, 200, 100, 50, 20, 10, 5, 1]
                for bill in bills:
                    count = amount // bill
                    amount = amount % bill
                    print("P", bill, "=", count)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- C. CONDITIONALS ----------------

def if_else():
    while True:
        heading("12. IF / ELSE")
        print("1. Check pass or fail")
        print("2. Check even or odd")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            grade = int(input("Enter your grade: "))
            if grade >= 75:
                print("PASSED")
            else:
                print("FAILED")
        elif choice == "2":
            number = int(input("Enter a number: "))
            if number % 2 == 0:
                print("The number is EVEN.")
            else:
                print("The number is ODD.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def password_check():
    while True:
        heading("13. IF / ELSE - PASSWORD CHECK")
        print("1. Try the password")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            correct_password = "python123"
            password = input("Enter password: ")
            if password == correct_password:
                print("ACCESS GRANTED")
            else:
                print("ACCESS DENIED")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def if_elif_else():
    while True:
        heading("14. IF / ELIF / ELSE")
        print("1. Check age group")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            age = int(input("Enter your age: "))
            if age <= 12:
                print("CHILD")
            elif age <= 19:
                print("TEENAGER")
            elif age <= 59:
                print("ADULT")
            else:
                print("SENIOR")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def nested_conditionals():
    while True:
        heading("15. NESTED CONDITIONALS")
        print("1. Check school admission")
        print("2. Check store discount")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            age = int(input("Enter your age: "))
            if age >= 18:
                grade = int(input("Enter your entrance test score: "))
                if grade >= 75:
                    print("You may enroll.")
                else:
                    print("Your test score is too low.")
            else:
                print("You must be at least 18.")
        elif choice == "2":
            total = float(input("Total purchase: "))
            if total >= 1000:
                print("You get a 10% discount.")
                print("Discount:", total * 0.10)
                print("Total to pay:", total * 0.90)
            else:
                print("No discount.")
                print("Total to pay:", total)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- D. LOOPS ----------------

def basic_for():
    while True:
        heading("16. BASIC FOR LOOP")
        print("1. Print a message five times")
        print("2. Repeat your own word")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            for number in range(5):
                print("Keep learning Python!")
        elif choice == "2":
            word = input("Enter a word: ")
            times = int(input("How many times? "))
            for number in range(times):
                print(word)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def for_range():
    while True:
        heading("17. FOR LOOP WITH RANGE")
        print("1. Count from 1 to 10")
        print("2. Choose your own range")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            for number in range(1, 11):
                print(number)
        elif choice == "2":
            start = int(input("Starting number: "))
            stop = int(input("Ending number: "))
            for number in range(start, stop + 1):
                print(number)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def for_step():
    while True:
        heading("18. FOR LOOP WITH STEP")
        print("1. Count by twos")
        print("2. Count by fives")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            for number in range(2, 21, 2):
                print(number)
        elif choice == "2":
            for number in range(5, 51, 5):
                print(number)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def nested_for():
    while True:
        heading("19. NESTED FOR LOOP")
        print("1. Make a 3 by 3 star grid")
        print("2. Make a number pattern")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            for row in range(3):
                for column in range(3):
                    print("*", end=" ")
                print()
        elif choice == "2":
            for row in range(1, 6):
                for column in range(1, row + 1):
                    print(column, end=" ")
                print()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def patterns():
    while True:
        heading("20. LOOP PATTERNS")
        print("1. Right triangle")
        print("2. Inverted triangle")
        print("3. Hollow square")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            for row in range(1, 6):
                for column in range(row):
                    print("*", end=" ")
                print()
        elif choice == "2":
            for row in range(5, 0, -1):
                for column in range(row):
                    print("*", end=" ")
                print()
        elif choice == "3":
            for row in range(5):
                for column in range(5):
                    if row == 0 or row == 4 or column == 0 or column == 4:
                        print("*", end=" ")
                    else:
                        print(" ", end=" ")
                print()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def while_flag():
    while True:
        heading("21. WHILE LOOP WITH FLAG")
        print("1. Simple login loop")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            correct_password = "hello"
            logged_in = False
            while logged_in == False:
                password = input("Enter password (hello): ")
                if password == correct_password:
                    print("LOGIN SUCCESSFUL")
                    logged_in = True
                else:
                    print("Wrong password. Try again.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def while_break_continue():
    while True:
        heading("22. WHILE LOOP, BREAK AND CONTINUE")
        print("1. Add numbers until zero")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            total = 0
            while True:
                number = int(input("Enter a number (0 to stop): "))
                if number == 0:
                    break
                if number < 0:
                    print("Negative numbers are skipped.")
                    continue
                total = total + number
                print("Current total:", total)
            print("Final total:", total)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- E. LISTS ----------------

def list_basics():
    while True:
        heading("23. LIST BASICS")
        print("1. Show list examples")
        print("2. Make your own list")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            fruits = ["apple", "banana", "mango"]
            print("Original list:", fruits)
            fruits.append("orange")
            print("After append:", fruits)
            fruits.remove("banana")
            print("After remove:", fruits)
            print("First item:", fruits[0])
            print("Number of items:", len(fruits))
        elif choice == "2":
            items = []
            for number in range(3):
                item = input("Enter an item: ")
                items.append(item)
            print("Your list:", items)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def list_categorization():
    while True:
        heading("24. LIST CATEGORIZATION")
        print("1. Group school subjects")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            subjects = []
            print("Enter three school subjects.")
            for number in range(3):
                subject = input("Subject: ")
                subjects.append(subject)
            print("Your subjects are:")
            for subject in subjects:
                print("-", subject)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def jeepney_manager():
    while True:
        heading("25. JEEPNEY PASSENGER MANAGER")
        print("1. Start jeepney activity")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            passengers = []
            seats = 5
            while True:
                print("\nPassengers:", passengers)
                print("1. Add passenger")
                print("2. Remove passenger")
                print("3. Show available seats")
                print("0. End ride")
                action = input("Choose: ")

                if action == "1":
                    if len(passengers) < seats:
                        name = input("Passenger name: ")
                        passengers.append(name)
                        print(name, "has boarded.")
                    else:
                        print("The jeepney is full.")
                elif action == "2":
                    name = input("Passenger name to remove: ")
                    if name in passengers:
                        passengers.remove(name)
                        print(name, "has left the jeepney.")
                    else:
                        print("Passenger not found.")
                elif action == "3":
                    print("Available seats:", seats - len(passengers))
                elif action == "0":
                    print("Thank you for riding!")
                    break
                else:
                    print("Invalid choice.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- F. FUNCTIONS ----------------

def say_hello(name):
    print("Hello,", name)


def add_numbers(first, second):
    return first + second


def draw_square(size):
    for row in range(size):
        for column in range(size):
            print("*", end=" ")
        print()


def function_library():
    while True:
        heading("26. FUNCTION LIBRARY")
        print("1. Greeting function")
        print("2. Add two numbers")
        print("3. Draw a square")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            name = input("Enter your name: ")
            say_hello(name)
        elif choice == "2":
            first = int(input("First number: "))
            second = int(input("Second number: "))
            print("Sum:", add_numbers(first, second))
        elif choice == "3":
            size = int(input("Enter square size: "))
            draw_square(size)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def functions_explained():
    while True:
        heading("27. FUNCTIONS EXPLAINED")
        print("A function is a named group of instructions.")
        print("1. See a greeting function")
        print("2. See a function that returns a sum")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            print("Example:")
            print("def greet():")
            print("    print('Hello!')")
            print()
            print("greet()")
            print("\nOutput:")
            print("Hello!")
        elif choice == "2":
            print("Example:")
            print("def add(a, b):")
            print("    return a + b")
            print()
            print("print(add(3, 4))")
            print("\nOutput:")
            print(add_numbers(3, 4))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- G. GAME AND OTHER ----------------

def number_game():
    while True:
        heading("28. MINI NUMBER GAME")
        print("Guess the secret number from 1 to 5.")
        print("1. Play")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            secret = 3
            guess = int(input("Your guess: "))
            if guess == secret:
                print("Correct! You win!")
            else:
                print("Not correct. The secret number was", secret)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def practice_challenge():
    while True:
        heading("29. TRY YOUR OWN PRACTICE")
        print("1. Practice addition")
        print("2. Practice multiplication")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            first = int(input("First number: "))
            second = int(input("Second number: "))
            answer = int(input("What is the sum? "))
            if answer == first + second:
                print("Correct answer!")
            else:
                print("The correct answer is", first + second)
        elif choice == "2":
            first = int(input("First number: "))
            second = int(input("Second number: "))
            answer = int(input("What is the product? "))
            if answer == first * second:
                print("Correct answer!")
            else:
                print("The correct answer is", first * second)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def command_reference():
    while True:
        heading("30. PYTHON COMMAND REFERENCE")
        print("1. print() and input()")
        print("2. Variables and data types")
        print("3. Math operators")
        print("4. Comparison operators")
        print("5. if, elif and else")
        print("6. for and while loops")
        print("7. Lists")
        print("8. Functions")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            print("print('Hello') - displays a message")
            print("input('Name: ') - asks the user to type")
        elif choice == "2":
            print("name = 'Kyla' - String")
            print("age = 18 - Integer")
            print("height = 1.5 - Float")
            print("student = True - Boolean")
        elif choice == "3":
            print("+ addition")
            print("- subtraction")
            print("* multiplication")
            print("/ division")
            print("% remainder")
        elif choice == "4":
            print("== equal")
            print("!= not equal")
            print("> greater than")
            print("< less than")
            print(">= greater than or equal")
            print("<= less than or equal")
        elif choice == "5":
            print("if - checks a condition")
            print("elif - checks another condition")
            print("else - runs when other conditions are false")
        elif choice == "6":
            print("for - repeats a set number of times")
            print("while - repeats while a condition is true")
            print("break - stops a loop")
            print("continue - skips to the next round")
        elif choice == "7":
            print("items = ['pen', 'book']")
            print("items.append('bag') - adds an item")
            print("items.remove('pen') - removes an item")
            print("len(items) - counts the items")
        elif choice == "8":
            print("def greet(): - creates a function")
            print("greet() - calls the function")
            print("return - sends a result back")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


# ---------------- MAIN MENU ----------------

def main_menu():
    while True:
        heading("PYTHON LEARNING PROGRAM - ITCS102")
        print("Kyla Aguilo | 026A-14509")
        print("=" * 45)
        print("--- A. BASICS AND STRINGS ---")
        print("1.  Hello World")
        print("2.  Data Types")
        print("3.  Escape Sequences")
        print("4.  Input and Type")
        print("5.  String Concatenation and Input")
        print("6.  ASCII Art")
        print("--- B. OPERATORS ---")
        print("7.  Arithmetic Operators")
        print("8.  Compound Assignment")
        print("9.  Relational Operators")
        print("10. Logical Operators")
        print("11. Money Breakdown")
        print("--- C. CONDITIONALS ---")
        print("12. If / Else")
        print("13. If / Else - Password Check")
        print("14. If / Elif / Else")
        print("15. Nested Conditionals")
        print("--- D. LOOPS ---")
        print("16. Basic For Loop")
        print("17. For Loop with Range")
        print("18. For Loop with Step")
        print("19. Nested For Loop")
        print("20. Loop Patterns")
        print("21. While Loop with Flag")
        print("22. While, Break and Continue")
        print("--- E. LISTS ---")
        print("23. List Basics")
        print("24. List Categorization")
        print("25. Jeepney Passenger Manager")
        print("--- F. FUNCTIONS ---")
        print("26. Function Library")
        print("27. Functions Explained")
        print("--- G. GAME AND OTHER ---")
        print("28. Mini Number Game")
        print("29. Practice Challenge")
        print("30. Python Command Reference")
        print("31. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-31): ")

        if choice == "1":
            hello_world()
        elif choice == "2":
            data_types()
        elif choice == "3":
            escape_sequences()
        elif choice == "4":
            eval_type()
        elif choice == "5":
            string_input()
        elif choice == "6":
            ascii_art()
        elif choice == "7":
            arithmetic()
        elif choice == "8":
            compound_assignment()
        elif choice == "9":
            relational()
        elif choice == "10":
            logical()
        elif choice == "11":
            money_breakdown()
        elif choice == "12":
            if_else()
        elif choice == "13":
            password_check()
        elif choice == "14":
            if_elif_else()
        elif choice == "15":
            nested_conditionals()
        elif choice == "16":
            basic_for()
        elif choice == "17":
            for_range()
        elif choice == "18":
            for_step()
        elif choice == "19":
            nested_for()
        elif choice == "20":
            patterns()
        elif choice == "21":
            while_flag()
        elif choice == "22":
            while_break_continue()
        elif choice == "23":
            list_basics()
        elif choice == "24":
            list_categorization()
        elif choice == "25":
            jeepney_manager()
        elif choice == "26":
            function_library()
        elif choice == "27":
            functions_explained()
        elif choice == "28":
            number_game()
        elif choice == "29":
            practice_challenge()
        elif choice == "30":
            command_reference()
        elif choice == "31":
            print("\nThank you for using the Python Learning Program!")
            print("Goodbye, Kyla!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 31.")
            pause()


main_menu()
