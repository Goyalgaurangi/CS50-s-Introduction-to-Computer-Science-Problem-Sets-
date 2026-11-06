
# Keep asking until a valid non-negative number is entered
while True:
    try:
        number = int(input("Number: "))

        if number >= 0:
            break

    except ValueError:
        pass

# Create a temporary copy of the number
temp = number

# Initialize variables
sum = 0
position = 0

# Apply Luhn's Algorithm
while temp > 0:

    # Get the last digit
    digit = temp % 10

    # If position is even, add digit directly
    if position % 2 == 0:
        sum += digit

    # If position is odd, multiply digit by 2
    else:
        product = digit * 2

        # Add both digits of the product
        sum += (product // 10) + (product % 10)

    # Remove the last digit
    temp //= 10

    # Move to next position
    position += 1


# Check whether checksum is valid
if sum % 10 != 0:
    print("INVALID")

else:

    # Calculate length of credit card number
    length = 0
    temp = number

    while temp > 0:
        temp //= 10
        length += 1

    # Get the first two digits
    temp = number

    while temp >= 100:
        temp //= 10

    two = temp
    one = temp // 10

    # Check card type
    if length == 15 and (two == 34 or two == 37):
        print("AMEX")

    elif length == 16 and (two == 51 or two == 52 or two == 53 or two == 54 or two == 55):
        print("MASTERCARD")

    elif (length == 13 or length == 16) and one == 4:
        print("VISA")

    else:
        print("INVALID")
