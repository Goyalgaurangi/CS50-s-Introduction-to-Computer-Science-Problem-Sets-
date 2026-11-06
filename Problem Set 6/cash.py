
from decimal import Decimal, InvalidOperation

# Keep asking until valid positive change is entered
while True:
    try:
        change = Decimal(input("Change Owed: "))

        # Reject negative and infinite values
        if change.is_finite() and change >= 0:
            break

    except InvalidOperation:
        pass

# Convert dollars into cents
change = int(change * 100)

# Initialize coin counter
coins = 0

# Calculate quarters (25 cents)
coins += change // 25
change %= 25

# Calculate dimes (10 cents)
coins += change // 10
change %= 10

# Calculate nickels (5 cents)
coins += change // 5
change %= 5

# Calculate pennies (1 cent)
coins += change

# Print total number of coins
print(coins)
