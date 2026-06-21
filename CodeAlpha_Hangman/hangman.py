from hangmanpics import hangman
import random

words = ["database", "network", "developer", "algorithm", "python", "app", "software"]

def guess_word():
    word = random.choice(words)
    print("Guess the word\n")
    return word

def is_present(letter):
    if letter.lower() in word.lower():
        return letter.lower()
    else:
        return False

def fill_blank(letter):
    global display_dash, word

    display_dash = list(display_dash)

    for i, l in enumerate(word):
        if letter == l:
            display_dash[i] = letter

    display_dash = "".join(display_dash)
    print(display_dash)

def make_hangman():
    global chances
    chances += 1
    print(hangman[chances])

def check_letter(user_choice):
    letter = is_present(user_choice)

    if letter:
        fill_blank(letter)
    else:
        make_hangman()

def check_word(user_choice):
    global is_win
    if user_choice.lower() == word.lower():
        is_win = True
    else:
        print("Wrong word!")
        print("YOU LOST 😢")
        print("The word was:", word)
        exit()

# Initial setup
chances = 0
is_win = False

word = guess_word()
display_dash = "-" * len(word)

print(display_dash)
print(hangman[0])

# Main loop
while chances <= 5 and not is_win:

    user_choice = input("Enter a letter or word: ").strip()

    if not user_choice:
        print("Please enter a letter or a word.")
        continue

    if not user_choice.isalpha():
        print("Letters only!")
        continue

    if len(user_choice) == 1:
        check_letter(user_choice)
    else:
        check_word(user_choice)

    if "-" not in display_dash:
        is_win = True

if is_win:
    print("CONGRATULATIONS! YOU WON 🎉")
else:
    print("YOU LOST 😢")
    print("The word was:", word)
