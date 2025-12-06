import math

def parseInput(input):
    if input[0] == 'L':
        return int(input[1:-1]) * -1
    return int(input[1:-1])


def turnDial(currentNum, move):
    newNum = (currentNum + move) % 100
    
    return newNum

def zeroesCrossed(currentNum, move):
    if(currentNum + move >= 100): #move dial right
        return math.floor((currentNum + move) / 100)
    elif(currentNum + move < 0 and currentNum + move > -100 and currentNum > 0): #mpve dial left 
        return 1
    elif(currentNum + move <= -100 and currentNum == 0):
        return math.floor(abs(currentNum+move) / 100)
    elif(currentNum + move <= -100):
        return 1 + math.floor(abs(currentNum+move) / 100)
    elif(currentNum + move == 0):
        return 1
    return 0



def main():
    numZeros = 0
    currentNum = 50
    try:
        with open("puzzle-input.txt", "r") as file:
            for line in file:
                
                move = parseInput(line) 
                numZerosCrossed = zeroesCrossed(currentNum, move)
                numZeros += numZerosCrossed
               
                print(f"currentNum: {currentNum}   move: {move}    numZeros: {numZerosCrossed}")
                currentNum = turnDial(currentNum, move)


    except FileNotFoundError:
        print("Error: The file 'example.txt' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    print(numZeros)



main()