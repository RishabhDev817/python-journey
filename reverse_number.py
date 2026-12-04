# Program to reverse the digits of an integer using a while loop

num = int(input("Enter an integer: "))
original = num
reversed_num = 0

# Handle negative numbers by working with the absolute value
is_negative = num < 0
num = abs(num)

# Extract digits one by one from right to left
while num > 0:
    digit = num % 10                  # Get the last digit
    reversed_num = reversed_num * 10 + digit
    num //= 10                        # Remove the last digit

if is_negative:
    reversed_num = -reversed_num

print(f"Reverse of {original} is: {reversed_num}")

