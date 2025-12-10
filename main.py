from itertools import combinations
import json
letters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
vowels = set("AEIOU")

with open("Oxford 5000.txt","r") as f:
    data = f.readlines()
    words  = [d.strip().upper() for d in data if len(d.strip()) == 4
        and d.strip().upper()[1] in vowels
        and d.strip().upper()[0] not in vowels
        and d.strip().upper()[2] not in vowels
        and d.strip().upper()[3] not in vowels]



possibleGuesses = list(combinations(letters,9))
contains = {L: set() for L in letters} # a dictionary containing sets for each letter which contain the words containing the letter
for word in words:
    for char in set(word):
        contains[char].add(word)

output = {}


for guess in possibleGuesses:
    guess = set(guess)
    eliminatedWords = set()
    for l in guess:
        eliminatedWords |= contains[l]
    survivingWords = len(words) - len(eliminatedWords)
    if survivingWords == 1:
        val = [word for word in words if word not in eliminatedWords][0]
        # print(val)
        # print(guess)
        key = "".join(guess)
        output[key] = val


with open("output.json","w") as f:
    json.dump(output,f)