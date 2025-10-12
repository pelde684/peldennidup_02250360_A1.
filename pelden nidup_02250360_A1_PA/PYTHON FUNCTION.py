# 1. Perfect Number Sum Calculator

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
    text = input("Enter a text string: ")
    vowels = "aeiouAEIOU"
    count = sum(1 for ch in text if ch in vowels)
    print(f"Number of vowels: {count}")



# 4. Average and Range Finder

def average_and_range():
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
    text = input("Enter a text string: ")
    reversed_text = text[::-1]
    word_count = len(text.split())
    print(f"Reversed string: {reversed_text}")
    print(f"Word count: {word_count}")



# 6. Specific Word Counter

def specific_word_counter():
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


# --------------------------------------------------------------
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
# --------------------------------------------------------------
if __name__ == "__main__":
    main()
