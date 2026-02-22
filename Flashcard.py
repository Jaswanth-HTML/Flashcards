import pandas as pd

class Flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    
    def __str__(self):
        return self.word + " (" + self.meaning + ")"
    
flash = []
print("Welcome to Flashcard application.")

while(True):
    word = input("Enter a word that you want to add to the flash cards:- ")
    meaning = input("Enter the meaning of the word you entered:- ")

    flash.append(Flashcard(word, meaning))
    try:
        option = int(input("Enter 0, if you want to add another flashcard otherwise enter 1:- "))
    except ValueError:
        print("\n You have entered a string. please enter a number")
    
    if(option):
        break

print("\nYour Flashcards")
for i in flash:
    print(">", i)