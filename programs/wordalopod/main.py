# Write your code below!

# TO DO: copy-paste core functions from previous steps

# TO DO: create a play_game() function

# TO DO: play_game() should hold important variables. For example, you'll need to save the output of some functions to lists - those empty lists need to be created!

# TO DO: play_game() should call core functions. Depending on how you've coded your functions, you will likely need to use a loop!

# TO DO: play_game() should let the user know if they won (found the word and end the game) or lost (ran out of attempts). If the player loses, the game should reveal what the secret word was!

from wonderwords import RandomWord

# create a function called choose_secret_word that accepts the length of a word as an argument

# update the starter code below and use it inside your choose_secret_word function!

def choose_secret_word(length):

    w = RandomWord()
    secret_word = w.word(word_min_length = length, word_max_length = length)
    return secret_word

# TO DO: create your get_player_guess function below!
def get_player_guess(word_list, num_letters):
    while True:
        guess = input("Enter your guess: ").lower()

        if len(guess) == num_letters and guess in word_list:
            return guess

        elif guess not in word_list:
            print("That word is not in our word list. Try again.")

        else:
            print("Invalid guess! Try again.")

# TO DO: Write a function below called get_letter_colors that returns a list of colors based on the player's guess!
def get_letter_colors(guess, secret_word):

    color_list = []

    word = secret_word
    guess_list = list(guess)
    secret_word_list = list(secret_word)
    
    index = 0                 
    while index < len(word):      
        # print(word[index])    
            

        if guess_list[index] == secret_word_list[index]:
            color_list.append("green")
            secret_word_list[index] = ""

        # elif guess_list[index] in secret_word_list:
        #     color_list.append("yellow")
        
        
        else:
            color_list.append("gray")

        index = index + 1

    index = 0                 
    while index < len(word):      
        # print(word[index])

        if color_list[index] == "gray":
            if guess_list[index] in secret_word_list:
                color_list[index] = "yellow"

                spot = secret_word_list.index(guess[index])
                secret_word_list[spot] = ""

        index = index + 1

    return color_list

def display_board(guess_list, color_list, word_len, max_attempts):
    """
    Shows guesses from guess_list with letters colored based on position from color_list
    """
    
    # subtract guesses made from total attempts allowed
    attempts_left = max_attempts - len(guess_list)

    print("\n--- Wordalopod CLI ---")
    print(f"Attempts left: {attempts_left}/{max_attempts}")

    # loop through every word in the list of guesses
    guess_list_index = 0
    while guess_list_index < len(guess_list):

        # capitalize current word in the guess list 
        current_word = guess_list[guess_list_index].upper()

        # add spaces between each letter for readability
        formatted_guess = " ".join(current_word)
        print(f"{formatted_guess}")

        # loops through every color in the color list
        color_list_index = 0
        while color_list_index < word_len:
            
            # save current color list to a variable
            current_color_list = color_list[guess_list_index]

            # print an emoji based on color list, use end argument to add new emojis to the same line
            if current_color_list[color_list_index] == "green":
                print("🟩", end=" ")
            elif current_color_list[color_list_index] == "yellow":
                print("🟨", end=" ")
            else:
                print("⬛", end=" ")
            
            color_list_index += 1
        guess_list_index += 1
        print("")
        
    # for every attempt left, print a row of dashes based on the length of the word
    attempt_index = 0
    while attempt_index < attempts_left:
        print("- " * word_len)
        attempt_index += 1

def play_game():
    secret_word = choose_secret_word(5)
    num_letters = 5
    max_attempts = 6
    word_list = RandomWord().filter(word_min_length = 5, word_max_length = 5)
    

    guesses = []
    colors = []

    while len(guesses) < max_attempts:
        display_board(guesses, colors, num_letters, max_attempts)

        guess = get_player_guess(word_list, num_letters)

        color_list = get_letter_colors(guess, secret_word)
        guesses.append(guess)
        colors.append(color_list)

        if guess == secret_word:
            break

    display_board(guesses, colors, num_letters, max_attempts)
    if guess == secret_word:
        print("You got it!")

    else:
        print("You lose!")
        print(f"The word was: {secret_word}")
        


play_game()






    