def reverse_sentence(sentence):
    sentence = sentence.split()
    sentence = sentence[::-1]

    return ' '.join(sentence)

print(reverse_sentence("npm  install   apt    sudo"))