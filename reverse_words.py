def reverse_words(sentence):
    return ' '.join(sentence.split()[::-1])

sentence = input("Enter sentence: ")
print(reverse_words(sentence))
