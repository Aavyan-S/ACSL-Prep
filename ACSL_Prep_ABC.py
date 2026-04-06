import math

def getInputs():
    global input1, input2, input3, num_of_inputs, inputs
    startingInput = input("Enter the starting input: ").split(", ")
    num_of_inputs = startingInput[0]
    input_1 = startingInput[1:3]
    input_2 = startingInput[3:5]
    if (int(num_of_inputs) == 3):
        input_3 = startingInput[5:]
    else:
        input_3 = []
    inputs = [input_1, input_2, input_3]
    for value in range(len(inputs)):
        try:
            if (inputs[value][1] == "A"):
                inputs[value][1] = 1
            elif (inputs[value][1] == "B"):
                inputs[value][1] = 2
            elif (inputs[value][1] == "C"):
                inputs[value][1] = 3
            else:
                inputs[value][1] = 0
        except IndexError:
            pass

def createNumberedArray():
    global numberedArray
    numberedArray = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]
    for value in range(len(inputs)):
        row = math.ceil(int(inputs[value][0]) / 3) - 1
        column = ((int(inputs[value][0]) % 3) + 2) % 3
        numberedArray[row][column] = inputs[value][1]

def solveArray():

    # Initialize Variables:
    global solvedArrayNumbers
    solvedArrayNumbers = numberedArray
    puzzleSolved = False
    row = 0
    column = 0

    while (not puzzleSolved):

        # Solving Logic:
        if (solvedArrayNumbers[row][column] == 0):
            entityFilled = True
            column += 1
            if (column > 2):
                row += 1
                column = 0
        else:
            entityFilled = False
            availableOptions = [1, 2, 3]
            for value in availableOptions:
                availableCounter = 0
                solvedArrayNumbers[row][column] = availableOptions[availableCounter]
                if ((solvedArrayNumbers[row][0] == solvedArrayNumbers[row][1] or solvedArrayNumbers[row][1] == solvedArrayNumbers[row][2] or solvedArrayNumbers[row][0] == solvedArrayNumbers[row][2]) or (solvedArrayNumbers[0][column] == solvedArrayNumbers[1][column] or solvedArrayNumbers[1][column] == solvedArrayNumbers[2][column] or solvedArrayNumbers[0][column] == solvedArrayNumbers[2][column])):
                    entityFilled = False
                    availableCounter += 1
                else:
                    entityFilled = True
                    break

        # Exit Logic:
        isBreaked = False
        for row in range(len(solvedArrayNumbers)):
            for column in range(len(solvedArrayNumbers[row])):
                if (solvedArrayNumbers[row][column] == 0):
                    puzzleSolved = False
                    isBreaked = True
                    break
            if (isBreaked):
                break

        if (not isBreaked):
            puzzleSolved = True

getInputs()
createNumberedArray()
solveArray()
print("STARTING ARRAY:")
print(f"{numberedArray[0]}\n{numberedArray[1]}\n{numberedArray[2]}")
print("ENDING ARRAY:")
print(f"{solvedArrayNumbers[0]}\n{solvedArrayNumbers[1]}\n{solvedArrayNumbers[2]}")