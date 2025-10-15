# gowtham_sum_of_digits.py
# Calculates the sum of digits of a given number

def sum_of_digits(num):
    total = 0
    while num > 0:
        total += num % 10
        num = num // 10
    return total

if __name__ == "__main__":
    number = int(input("Enter a number: "))
    print(f"The sum of digits of {number} is {sum_of_digits(number)}")
