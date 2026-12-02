

numbers_with_frequency = {}
with open('input.txt', 'r') as f:
    for line in f.readlines():
        number = int(line)
        if number in numbers_with_frequency:
            numbers_with_frequency[number] += 1
        else:
            numbers_with_frequency[number] = 1

numbers_with_frequency = sorted(numbers_with_frequency.items(), key=lambda item: item[1], reverse=False)
key_numbers = [x[0] for x in numbers_with_frequency[:3]]

print(key_numbers)

product = 1
for number in key_numbers:
    product *= number

print(product)
