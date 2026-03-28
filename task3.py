def filter_even_numbers(numbers):
    return [number for number in numbers if number % 2 == 0]


sample_numbers = [2, 5, 45, 344, 47, 0, 255, -2]
even_numbers = filter_even_numbers(sample_numbers)

print("Original list:", sample_numbers)
print("Even numbers only:", even_numbers)
