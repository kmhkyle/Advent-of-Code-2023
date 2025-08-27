f = open('Day_1_Input.txt', 'r')

lines = f.read().split('\n')

## Part 1 ###
cleanedList = []
for line in lines:
    newLine =  ''
    for char in line:
        if char.isdigit():
            newLine += char
    cleanedList.append(newLine)

total = 0
for i in cleanedList:
    firstDigit = i[0]
    lastDigit = i[len(i) - 1]
    num = firstDigit + lastDigit  
    total += int(num)   

print(total)

### Part two ###
numbers = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6', 'seven': '7', 'eight': '8', 'nine': '9'}

cleanedList = []
for line in lines:
    characters = ''
    for char in line:
        characters += char
        for word, num in numbers.items():
            characters = characters.replace(word, num)
    newLine =  ''
    for char in characters:
        if char.isdigit():
            newLine += char
    cleanedList.append(newLine)

total = 0
for i in cleanedList:
    firstDigit = i[0]
    lastDigit = i[len(i) - 1]
    num = firstDigit + lastDigit  
    total += int(num)   

print(total)