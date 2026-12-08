from words import WORDS
import random
import time
word_list = WORDS

def check_number_letter(letter, word):
    index = 0
    count = 0
    while index < 5:
        if word[index] == letter:
            count += 1
        index += 1
    return count
def check_all_gray(list):
    index = 0
    while index < len(list):
        if list[index] != "gray":
            return False
        index +=1
    return True
def get_secret_word(valid_words):
    while True:
        word = input(f"What is your 5 letter word for the computer to guess? Choose aaaaa for a random word. ")
        word = word.lower()
        if word in valid_words and len(word) == 5:
            return word
        elif word == "aaaaa":
            word = random.choice(valid_words)
            print(f"Random word is {word}.")
            return word
        elif len(word) != 5:
            print("Not five letters!")
        else:
            print("Not on word list!") 

def get_computer_guess(valid_words, guesses, colors, gray_list):
    first_guess = ["crane", "slate", "trace", "crate", "roate", "adieu", "audio", "stare", "arise", "raise"]
    if len(guesses) == 0:
        computer_guess = random.choice(first_guess)
        return computer_guess
    elif check_all_gray(colors[-1]) == True:
        computer_guess = random.choice(valid_words)
        return computer_guess
    else:
        num = random.randint(0, len(word_list))
        start = num
        while True:
            letter_in_word = 0
            while letter_in_word < 5:
                # if colors[-1][letter_in_word] == "gray" and check_number_letter(guesses[-1][letter_in_word], guesses[-1]) == 1 and guesses[-1][letter_in_word] not in gray_list:
                if colors[-1][guesses[-1].index(guesses[-1][letter_in_word])] == "gray" and guesses[-1][letter_in_word] not in gray_list:
                    gray_list.append(guesses[-1][letter_in_word])
                if colors[-1][letter_in_word] == "green" and guesses[-1][letter_in_word] != valid_words[num][letter_in_word]:
                    break
                elif colors[-1][letter_in_word] == "yellow" and guesses[-1][letter_in_word] not in valid_words[num]:
                    break
                elif colors[-1][letter_in_word] == "yellow" and guesses[-1][letter_in_word] == valid_words[num][letter_in_word]:
                    break
                if valid_words[num][letter_in_word] in gray_list:
                    break
                if valid_words[num] in guesses:
                    break
                if letter_in_word == 4:
                    return valid_words[num]
                letter_in_word += 1
            num = (num + 1) % len(valid_words)
            if num == start:
                print("Error \nComputer gives up and you win! ")
                return "_____"
                
    
def get_letter_colors(guess,secret_word):
    colors = [""] * 5
    guess = list(guess)
    secret_word = list(secret_word)
    index = 0
    while index < len(guess):
        if secret_word[index] == guess[index]:
            colors[index] = "green"
            secret_word[index] = "*"
        else:
            colors[index] = "gray"
        index += 1
    index = 0
    while index < len(guess):
        if colors[index] == "gray":
            if guess[index] in secret_word:
                colors[index] = "yellow"
                secret_word[secret_word.index(guess[index])] = "*"
        index += 1
    return colors

def display_board(guess_list, color_list, word_len, max_attempts):
    attempts_left = max_attempts - len(guess_list)

    print("\n--- Wordle ---")
    print("Attempts left:", "\n",attempts_left)
    guess_list_index = 0
    while guess_list_index < len(guess_list):
        current_word = guess_list[guess_list_index].upper()
        formatted_guess = " ".join(current_word)
        print(f"{formatted_guess}")
        color_list_index = 0
        while color_list_index < word_len:
            current_color_list = color_list[guess_list_index]
            if current_color_list[color_list_index] == "green":
                print("🟩", end=" ")
            elif current_color_list[color_list_index] == "yellow":
                print("🟨", end=" ")
            else:
                print("⬛", end=" ")
            
            color_list_index += 1
        guess_list_index += 1
        print("")
    attempt_index = 0
    while attempt_index < attempts_left:
        print("- " * word_len)
        attempt_index += 1
def play_game():
    colors = []
    guesses = []
    gray_list = []
    word = get_secret_word(word_list)
    attemps = 0
    while True:
        if attemps == 6:
            print(f"You win! The computer couldn't guess {word}!")
            break
        computer_guess = get_computer_guess(word_list, guesses, colors, gray_list)
        if computer_guess == "_____":
            break
        guesses.append(computer_guess)
        colors.append(get_letter_colors(guesses[-1],word))
        print(f"What is your 5 letter word guess, computer? ", end="")
        time.sleep(2)
        print(guesses[-1])
        display_board(guesses, colors, 5, 6)
        if guesses[-1] == word:
            print(f"The computer guessed {word}.")
            break
        attemps += 1

# Game Play

while True:
    play_game()
    keep_playing = input("Do you want to keep playing (Y/N)? ").lower()
    if keep_playing == "n" or keep_playing == "no":
        break
