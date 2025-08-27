f = open('Day_2_Input.txt', 'r')

lines = f.read().split('\n')



### Part One ###
constraints = {'red': 12, 'green': 13, 'blue': 14}
gameid = 0
total = 0
for line in lines:
    validGame = True
    gameid += 1
    games = line.split(':')[1].split(';')
    for game in games:
        cubes = game.split(',')
        for cube in cubes:
            breakdown = cube.strip().split()
            if constraints[breakdown[1]] < int(breakdown[0]):
                validGame = False
                break       
    if validGame:
        total += gameid
print(total)

### Part Two ###

total = 0
for line in lines:
    gameTotal = 1
    numCubs = {'red': 0, 'green': 0, 'blue': 0}
    games = line.split(':')[1].split(';')
    for game in games:
        cubes = game.split(',')
        for cube in cubes:
            breakdown = cube.strip().split()
            if numCubs[breakdown[1]] < int(breakdown[0]):
                numCubs[breakdown[1]] = int(breakdown[0])
    for key, value in numCubs.items():
        gameTotal *= value
    total += gameTotal
print(total)