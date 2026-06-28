import pandas

phonetic_alphabet = pandas.read_csv("Day 26/NATO-alphabet-start/nato_phonetic_alphabet.csv")

phonetic_dict = {phonetic.letter: phonetic.code for (alphabet,phonetic) in phonetic_alphabet.iterrows()}

#print(phonetic_dict.items())

word = input("Enter a word: ")
word_phonetic = [phonetic_dict[letter.upper()] for letter in word]
print(word_phonetic)

"""i = 0

for (index, row) in phonetic_alphabet.iterrows():
    print(row.code)
    print("\n \n")
    i += 1

    if i == 5:
        break
        
"""
