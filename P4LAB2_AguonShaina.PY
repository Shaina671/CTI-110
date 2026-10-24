# Name: Shaina Aguon
# Date: 10/24/2026
# Assignment: P4LAB2
# Description: This program asks the user for an integer,
# displays its multiplication table (1-12) if it is 0 or greater,
# handles negative numbers, and uses loops to repeat based on user input.

# Pseudocode:
# 1. Initialize run_program variable as "yes" to start the while loop.
# 2. While run_program equals "yes":
# a. Prompt user to enter an integer.
# b. Check if the integer is greater than or equal to 0.
# c. If yes, use a for loop from 1 to 12 to calculate and print the multiplication table.
# d. If negative, display an error message stating negative numbers are not accepted.
# e. Ask the user if they want to run the program again ("yes" or "no").
# f. Update run_program based on their answer to either repeat or exit.
# 3. Print exit message when the loop terminates.

run_program = "yes"

while run_program == "yes":
    # Ask the user to enter an integer
    user_num = int(input("Enter an integer: "))

    # Check if the integer is 0 or greater
    if user_num >= 0:
        # Use a for loop to display the multiplication table from 1 to 12
        for i in range(1, 13):
            print(f"{user_num} * {i} = {user_num * i}")
    else:
        # Display message if a negative value is entered
        print("This program does not handle negative numbers.")

    # Ask the user if they want to run the program again
    run_program = input("Would you like to run the program again? ").lower()

print("Exiting program...")