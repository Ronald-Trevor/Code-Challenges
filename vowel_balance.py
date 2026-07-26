import re

def divideWord(word):
    vowels = 'aeiou'
    firstHalf = len(word)//2
    halfString = word[:firstHalf]
    otherHalf = word[firstHalf:]
    countFirstHalf = len(re.findall(f"[{vowels}]",halfString.lower()))
    countSecondHalf = len(re.findall(f"[{vowels}]",otherHalf.lower()))

    return countFirstHalf == countSecondHalf