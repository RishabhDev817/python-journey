# Program to check whether a number is prime using a for loop

num = int(input("Enter a number: "))

# Numbers less than or equal to 1 are not prime
if num <= 1:
    print(f"{num} is not a prime number.")
else:
    # Check for any divisor from 2 up to the square root of num
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print(f"{num} is not a prime number (divisible by {i}).")
            break
    else:
        # Runs only if the loop completed without hitting 'break'
        print(f"{num} is a prime number.")

