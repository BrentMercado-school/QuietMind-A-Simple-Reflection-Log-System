from datetime import datetime

reflections = []
# MAIN FUNCTIONS
def save_reflection(filename, text):
    try:
        while text.strip() == "":
            print("An Empty Text is not allowed!")
            text = input("Please enter a text to be saved: ")

        now = datetime.now()
        timestamp = now.strftime("[%Y-%m-%d %H:%M]")

        with open(filename, "a") as f:
            f.write(f"{timestamp} {text}\n")
            reflections.append({"timestamp": timestamp, "text": text})
            f.close()

        print("\nSaving your reflection...\nReflections saved successfully!\n")

    except Exception as e:
        print(f"An error occurred: {e}")

def display_reflections(filename):
    if len(reflections) == 0:
        print("No reflections saved!\n")
    else:
        file = open(filename, "r")
        print(file.read())
        file.close()
        input("Press Enter to return to menu...")
        print("\n")

def search_reflection(keyword):
    if len(reflections) == 0:
        print("No reflections saved!\n")
    else:
        count = 0
        founded_reflections = []
        for reflection in reflections:
            for text in reflection.values():
                text.split()
                if keyword.lower() in text.lower():
                    count += 1
                    founded_reflections.append({"timestamp": reflection["timestamp"], "text": reflection["text"]})
        if count != 0:
            print(f"\nSearching...\nFound {count} matching reflection(s):\n")
            for reflection in founded_reflections:
                print(f"{reflection['timestamp']} {reflection['text']}\n")

            input("Press Enter to return to menu...")
            print("\n")
        else:
            print(f"\nNo reflections found that contains {keyword}!")
            input("Press Enter to return to menu...")
            print("\n")

#HELPER
def display_menu():
    print("---------------------------------")
    print("\tQUIETMIND REFLECTION LOG")
    print("---------------------------------")
    print("1. Add a New Reflection\n2. View All Reflections\n3. Search Reflections\n4. Exit")

def get_user_input():
    try:
        user_input = int(input("Choose an option: "))
        if user_input < 1 or user_input > 4:
            print("Invalid choice! Please enter a number between 1 and 4.\n")
        else:
            return user_input

    except ValueError:
        print("Invalid choice! Please enter a number between 1 and 4.\n")

#START
with open("reflections.txt", "w") as f:
    f.write("---- All Saved Reflections ----\n")
    f.close()

while True:
    display_menu()
    user_input = get_user_input()

    if user_input == 1:
        print("\nEnter your reflection:")
        save_reflection("reflections.txt", input())

    elif user_input == 2:
        print("\n")
        display_reflections("reflections.txt")

    elif user_input == 3:
        search_reflection(input("\nEnter a keyword to search: "))

    elif user_input == 4:
        print("\nThank you for using QuietMind.\nTake care, and see you next time!")
        exit()
