numbers = input("Enter a list of numbers: ") 
sorted = []
length = len(numbers)
i=0
while i<length:
    j=0
    while j < i:
        if len(sorted) == 0:
            sorted.append(numbers[i])
            break
        if numbers[i] < sorted[j]:
            sorted.insert(j, numbers[i])
            break
        j += 1
        if j == i:
            sorted.append(numbers[i])
    i += 1

print(sorted)
