# Shaina Aguon

# 11/30/2026

# P5LAB

# Simulate a self-checkout machine using loops, functions, and the random module to calculate and disperse change.



# Pseudocode:

# 1. Import the random module.

# 2. Define disperse_change(change) to convert change owed into cents and calculate dollars, quarters, dimes, nickels, and pennies.

# 3. Display each coin/dollar amount if greater than zero (or "No change" if 0).

# 4. Define main() to generate a random float amount owed between 0.01 and 100.00.

# 5. Prompt the user for the amount of cash put into the self-checkout.

# 6. Calculate change owed and call disperse_change(change).

# 7. Call main() to execute the program.



import random





def disperse_change(change):

    # Convert float change to integer cents to avoid floating-point rounding errors

    cents = round(change * 100)



    if cents == 0:

        print("No change")

        return



    dollars = cents // 100

    cents %= 100



    quarters = cents // 25

    cents %= 25



    dimes = cents // 10

    cents %= 10



    nickels = cents // 5

    cents %= 5



    pennies = cents



    if dollars > 0:

        print(f"{dollars} {'Dollar' if dollars == 1 else 'Dollars'}")

    if quarters > 0:

        print(f"{quarters} {'Quarter' if quarters == 1 else 'Quarters'}")

    if dimes > 0:

        print(f"{dimes} {'Dime' if dimes == 1 else 'Dimes'}")

    if nickels > 0:

        print(f"{nickels} {'Nickel' if nickels == 1 else 'Nickels'}")

    if pennies > 0:

        print(f"{pennies} {'Penny' if pennies == 1 else 'Pennies'}")





def main():

    # Generate random amount owed

    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"You owe ${amount_owed:.2f}")



    # Prompt user for cash input

    cash_put = float(input("How much cash will you put in the self-checkout? "))



    # Optional loop check in case user enters less cash than owed

    while cash_put < amount_owed:

        print("Insufficient cash entered. Please enter an amount at least equal to what you owe.")

        cash_put = float(input("How much cash will you put in the self-checkout? "))



    # Calculate and display change owed

    change_owed = round(cash_put - amount_owed, 2)

    print(f"Change is: ${change_owed:.2f}\n")



    # Call function to disperse change

    disperse_change(change_owed)





# Call the main function

main()