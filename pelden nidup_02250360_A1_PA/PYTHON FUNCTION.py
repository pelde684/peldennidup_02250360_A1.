# 1. Perfect Number Sum Calculator

"""
   Finds and sums all perfect numbers within a user-specified range.

    A perfect number is a positive integer that is equal to the sum of its
    proper divisors (excluding itself). For example, 6 is a perfect number
    because 1 + 2 + 3 = 6.

    The function:
      - Prompts the user to enter the start and end of a range.
      - Identifies all perfect numbers within that range.
      - Prints the list of perfect numbers and their total sum.
      - Displays a message if no perfect numbers are found.

    Example:
        Input:
            Enter the start of the range: 1
            Enter the end of the range: 1000

        Output:
            Perfect numbers between 1 and 1000: [6, 28, 496]
            Sum of perfect numbers: 530
    """

def perfect_number_sum():
    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))

    def is_perfect(n):
        if n < 2:
            return False
        divisors = [i for i in range(1, n) if n % i == 0]
        return sum(divisors) == n

    perfect_nums = [n for n in range(start, end + 1) if is_perfect(n)]
    print(f"Perfect numbers in range: {perfect_nums}")
    print(f"Sum of perfect numbers: {sum(perfect_nums)}")



# 2. Weight Unit Converter

def weight_converter():
    """
    Converts weight between kilograms and pounds based on user input.

    The function:
      - Prompts the user to enter a numeric weight value.
      - Asks whether to convert from kilograms to pounds ('K') 
        or from pounds to kilograms ('P').
      - Performs the appropriate conversion and displays the result.
      - Displays an error message if the user enters an invalid option.

    Conversion formulas:
        1 kilogram = 2.205 pounds
        1 pound = 1 / 2.205 kilograms

    Example:
        Input:
            Enter the weight value: 50
            Enter 'K' for kilograms to pounds or 'P' for pounds to kilograms: K

        Output:
            50.0 kilograms = 110.25 pounds
    """
    value = float(input("Enter the weight value: "))
    direction = input("Enter 'K' for kilograms to pounds or 'P' for pounds to kilograms: ").upper()

    if direction == 'K':
        result = value * 2.205
        print(f"{value} kilograms = {round(result, 2)} pounds")
    elif direction == 'P':
        result = value / 2.205
        print(f"{value} pounds = {round(result, 2)} kilograms")
    else:
        print("Invalid input! Please enter 'K' or 'P'.")



# 3. Vowel Counter

def vowel_counter():
      """
    Counts the number of vowels in a given text string.

    The function:
      - Prompts the user to enter a line of text.
      - Counts how many vowels (a, e, i, o, u — both uppercase and lowercase)
        appear in the text.
      - Displays the total vowel count.

    Example:
        Input:
            Enter a text string: Hello World
        Output:
            Number of vowels: 3
    """
text = input("Enter a text string: ")
vowels = "aeiouAEIOU"
count = sum(1 for ch in text if ch in vowels)
print(f"Number of vowels: {count}")



# 4. Average and Range Finder

def average_and_range():
     """
    Calculates and displays the average and range of a set of user-entered numbers.

    The function:
      - Prompts the user to specify how many numbers they want to enter.
      - Accepts that many numeric inputs from the user.
      - Calculates the average (mean) and range (difference between the largest 
        and smallest number).
      - Displays both values rounded to two decimal places.

    Example:
        Input:
            How many numbers do you want to enter? 4
            Enter number 1: 10
            Enter number 2: 20
            Enter number 3: 30
            Enter number 4: 40

        Output:
            Average: 25.0, Range: 30.0
    """
n = int(input("How many numbers do you want to enter? "))
numbers = []

for i in range(n):
        num = float(input(f"Enter number {i + 1}: "))
        numbers.append(num)

avg = sum(numbers) / n
rng = max(numbers) - min(numbers)
print(f"Average: {round(avg, 2)}, Range: {round(rng, 2)}")



# 5. String Reverser with Word Count

def string_reverser_word_count():
    """
    Reverses a user-entered text string and counts the number of words in it.

    The function:
      - Prompts the user to enter a text string.
      - Reverses the entire string using slicing.
      - Counts the total number of words in the string (words separated by spaces).
      - Displays both the reversed string and the word count.

    Example:
        Input:
            Enter a text string: Hello world from Python
        Output:
            Reversed string: nohtyP morf dlrow olleH
            Word count: 4
    """
    text = input("Enter a text string: ")
    reversed_text = text[::-1]
    word_count = len(text.split())
    print(f"Reversed string: {reversed_text}")
    print(f"Word count: {word_count}")



# 6. Specific Word Counter

def specific_word_counter():
     """
    Counts occurrences of specific words ("is", "are", "has", "have") in a text file.

    The function:
      - Prompts the user to enter the name of a text file (e.g., sample.txt).
      - Reads the file content and converts it to lowercase.
      - Counts how many times each of the target words ["is", "are", "has", "have"] 
        appear in the file.
      - Displays the individual counts for each word and the total.
      - Handles the case where the file is not found.

    Example:
        Input:
            Enter the filename (e.g. sample.txt): sample.txt
        Output:
            Word occurrences:
              is: 5
              are: 3
              has: 2
              have: 4
            Total occurrences: 14
    """
filename = input("Enter the filename (e.g. sample.txt): ")
target_words = ["is", "are", "has", "have"]
try:
        with open(filename, "r") as f:
            text = f.read().lower()
            words = text.split()
            count = sum(words.count(word) for word in target_words)
        print(f"Total occurrences of {target_words}: {count}")
except FileNotFoundError:
        print("Error: File not found. Please make sure the file exists in the same folder.")



# Main Menu

def main():
    while True:
        print("\n========= MAIN MENU =========")
        print("1. Perfect Number Sum Calculator")
        print("2. Weight Unit Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverser with Word Count")
        print("6. Specific Word Counter (from text file)")
        print("7. Exit")
        print("==========")

        choice = input("Enter your choice (1–7): ")

        if choice == "1":
            perfect_number_sum()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            vowel_counter()
        elif choice == "4":
            average_and_range()
        elif choice == "5":
            string_reverser_word_count()
        elif choice == "6":
            specific_word_counter()
        elif choice == "7":
            print("Goodbye")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")

        again = input("\nDo you want to perform another operation? (y/n): ").lower()
        if again != 'y':
            print("Kadrinchoe La")
            break


# --------------------------------------------------------------
# Run the Program

if __name__ == "__main__":
   main()
