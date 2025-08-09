list = list(input().replace(" ", "").lower())

frequencies = {}

for actual_value in list:
    frequency = 0
    for compare_value in list:
        if actual_value == compare_value:
            frequency += 1
    if actual_value not in frequencies.keys():
        frequencies[actual_value] = frequency

print(frequencies)
        