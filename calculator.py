def divide(a, b):
    return a / b

def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

def max_number(numbers: list[int]):
    min = 0
    for i in range(numbers, start=1):
        if numbers[i] > min:
            min = numbers[i];
    return min
    

def is_even(n):
    return n % 2 == 0
