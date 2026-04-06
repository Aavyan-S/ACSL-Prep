def getInputs():
    global N, P, D
    N = int(input("Enter a value N: "))
    P = int(input("Enter a value P: "))
    D = int(input("Enter a value D: "))

def listN():
    global N_list
    N_list = [int(value) for value in str(N)]

def getNAtP():
    global nAtP
    nAtP = N_list[len(N_list)-P]

def replaceNAtP():
    global newNAtPList, newNAtP
    if 0 <= nAtP <= 4:
        newNAtPList = [int(value) for value in str(abs(nAtP + D))]
        newNAtP = int(newNAtPList[len(newNAtPList)-1])
    elif 5 <= nAtP <= 9:
        newNAtPList = [int(value) for value in str(abs(nAtP - D))]
        newNAtP = int(newNAtPList[0])
    
    N_list[len(N_list)-P] = newNAtP
def replaceNVals():
    for i in range(len(N_list)-P+1, len(N_list)):
        N_list[i] = 0

def compileNewN():
    global newN
    newN = 0
    for i in range(0, len(N_list)):
        newN += N_list[len(N_list)-1-i] * (10 ** i)

def main():
    getInputs()
    print("N is: " + str(N))
    listN()
    print("List of N is: " + str(N_list))
    getNAtP()
    print("N at P is: " + str(nAtP))
    replaceNAtP()
    replaceNVals()
    print("Replaced N_List values are: " + str(N_list))
    compileNewN()
    print(newN)

main()