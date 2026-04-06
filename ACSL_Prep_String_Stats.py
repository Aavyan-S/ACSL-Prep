def getInputs():
    global startingSentence
    startingSentence = input("What is the sentence: ")

def getStringLetters():
    global sentenceLettersListLower, sentenceLettersList
    sentenceLettersList = [char for char in startingSentence if char.isalpha()]
    sentenceLettersListLower = [char.lower() for char in startingSentence if char.isalpha()]

def getUniqueLetters():
    global uniqueLetters
    uniqueLetters = []
    for i in range(0, len(sentenceLettersListLower)):
        if (sentenceLettersListLower[i] not in uniqueLetters) and (sentenceLettersListLower[i] != " ") and (sentenceLettersListLower[i] != ","):
            uniqueLetters.append(sentenceLettersListLower[i])

def getVowels():
    global vowels
    vowels = []
    for i in range(0, len(sentenceLettersListLower)):
        if (sentenceLettersListLower[i] in "aeiou"):
            vowels.append(sentenceLettersListLower[i])

def getUpper():
    global upper
    upper = []
    for i in range(0, len(sentenceLettersList)):
        if sentenceLettersList[i].isupper():
            upper.append(sentenceLettersList[i])

def getFrequentLetterTimes():
    global frequent, times
    frequent = {}
    for i in range(0, len(sentenceLettersListLower)):
        char = sentenceLettersListLower[i]
        if char != " " and char != ",":
            if char not in frequent:
                frequent[char] = 1
            else:
                frequent[char] += 1
    times = max(frequent.values())

def getLongestWord():
    global words
    words = max(startingSentence.replace(",", "").split(), key=len)

def main():
    getInputs()
    getStringLetters()
    getUniqueLetters()
    getVowels()
    getUpper()
    getFrequentLetterTimes()
    getLongestWord()
    print(len(uniqueLetters))
    print(len(vowels))
    print(len(upper))
    print(times)
    print(words)

main()