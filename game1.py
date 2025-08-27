import pandas as pd
import random

def hangman(secret_word):

    secret_word = secret_word.lower()
    guessed = ["_"] * len(secret_word)
    mistakes = 0
    max_mistakes = 6


    hangman_stages = [
        """
        ------
        |    |
        |
        |
        |
        |
        --------
        """,
        """
        ------
        |    |
        |    O
        |
        |
        |
        --------
        """,
        """
        ------
        |    |
        |    O
        |    |
        |
        |
        --------
        """,
        """
        ------
        |    |
        |    O
        |   /|
        |
        |
        --------
        """,
        """
        ------
        |    |
        |    O
        |   /|\
        |
        |
        --------
        """,
        """
        ------
        |    |
        |    O
        |   /|\
        |   /
        |
        --------
        """,
        """
        ------
        |    |
        |    O
        |   /|\
        |   / \
        |
        --------
        """
    ]
    print("Hello to Hangman game")
    print(" ".join(guessed))

    while mistakes < max_mistakes and "_" in guessed:
        guess = input("enter the letter").lower()
        while len(guess) != 1 or not guess.isalpha():
            guess = input("wrong input try agan").lower()

        if guess in secret_word:
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    guessed[i] = guess
        else:
            mistakes += 1

        print(hangman_stages[mistakes])
        print(" ".join(guessed))

    if "_" not in guessed:
        print("Vectory", f"the secret word is {secret_word}")
    else:
        print("Game Over", f"the secret word is {secret_word}")





data=pd.read_csv('names2.csv', encoding='utf-8')
word_list = data['names'].tolist()


pd.set_option('display.max_rows', 500)
c= True

# print(data)
while c:
    x = int(input("Enter a number:\n1 to play\n2 to exit\n"))
    if x == 1:
        secret_word = random.choice(word_list)
        hangman(secret_word)
    elif x == 2:
        c= False
    else:
        print("wrong input")


