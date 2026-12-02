def custom_reverse_words(sentence):
    words = sentence.split()
    if len(words) > 1:
        # Move last word to first, keep the rest order
        return ' '.join([words[-1]] + words[:-1])
    return sentence

sentence = input("Enter sentence: ")
print(custom_reverse_words(sentence))
