def get_longest_word(sentence):
    sentence = sentence.replace(".","")
    words = sentence.split(" ")
    longest_word = ""
    for word in words:
        if len(longest_word) < len(word):
            longest_word = word


    return longest_word

print(get_longest_word("coding is fun trevor"))