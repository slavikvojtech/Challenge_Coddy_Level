
while True:
    level = int(input("Your level 1-20\n"))

    has_training = input(
        "Do you have training ? (Yes/No)\n").strip().upper() == "Yes"
    level_message = "None"

    # Write your code below
    if level <= 0:
        level_message = "Invalid level"
    elif level >= 1 and level <= 5:
        level_message = "Basic weapons only"
    elif level >= 6 and level <= 10:
        if has_training:
            level_message = "Access to advanced weapons granted"
        else:
            level_message = "Need weapon training first"
    elif level >= 11:
        level_message = "Access to all weapons granted"

    # Don't change below this line
    print(level_message)
    print("-----")

    # Ask if the user wants to continue
    again = input(
        "Do you want to enter another level? (Yes/No)\n").strip().lower()
    if again != "yes":
        print("Goodbye!")
        break
