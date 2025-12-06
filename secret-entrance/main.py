

def parseInput(input):
    if input[0] == 'L':
        return int(input[1:-1]) * -1
    return int(input[1:-1])


def turnDial(currentNum, move):
    newNum = (currentNum + move) % 100
    
    return newNum

def main():
    numZeros = 0
    currentNum = 50
    try:
        with open("puzzle-input.txt", "r") as file:
            for line in file:
                
                move = parseInput(line) 
                print("Current number: " + str(currentNum) + "   move: " + str(move))
                currentNum = turnDial(currentNum, move)
                if(currentNum == 0):
                    numZeros += 1

    except FileNotFoundError:
        print("Error: The file 'example.txt' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    print(numZeros)



main()