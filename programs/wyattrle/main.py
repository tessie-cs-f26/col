print("Welcome to Wyattrle! (Powered by Noah's Word List inc.)")

from words import WORDS

def choose_secret_word():
    from words import WORDS
    import random
    ze_index=random.randint(0,5756)
    secret_word=WORDS[ze_index]
    return(secret_word)

num_letters = 5 

all_words = WORDS

def get_player_guess(lst,num_letters):
    count=0
    while count<=1:
        guess=str(input("What is your guess? "))
        guess=guess.lower()
        if len(guess)==num_letters and guess in all_words:
            return guess
            count+=1
        elif len(guess)!=num_letters and guess in all_words:
            print("That word is not the right amount of letters!")
            pass
        elif len(guess)==num_letters and guess not in all_words:
            print("That word is not in the list!")
            pass
        elif len(guess)!=num_letters and guess not in all_words:
            print("That word is no bueno!")
            pass

def get_letter_colors(guess,secret_word):
    guess=list(guess)
    secret_word=list(secret_word)
    color_list=[]
    count=0
    while count<len(guess):
        current_letter=guess[count]
        if current_letter==secret_word[count]:
            color_list.append("green")
            secret_word[count]=1331
        elif current_letter!=secret_word[count]:
            color_list.append("gray")
        count+=1
    count=0
    new_color_list=[]
    while count<len(guess):
        color_current=color_list[count]
        if color_current=="green":
            new_color_list.append("green")
        elif color_current=="gray":
            if guess[count] in secret_word:
                new_color_list.append("yellow")
                secret_word[secret_word.index(guess[count])]=14641
            else:
                new_color_list.append("gray")
        count+=1
    return new_color_list

def display_board(guess_list, color_list, word_len, max_attempts):
    """
    Shows guesses from guess_list with letters colored based on position from color_list
    """
    
    # subtract guesses made from total attempts allowed
    attempts_left = max_attempts - len(guess_list)

    print("\n--- Wyattrle CLI ---")
    print("Attempts left:", attempts_left, "/", max_attempts, "\n")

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
        
    attempt_index = 0
    while attempt_index < attempts_left:
        print("- " * word_len)
        attempt_index += 1
        
def random_game():
    allowed_guesses=int(input("How many guesses do you want?" ))
    if allowed_guesses>12:
        lots=input("That's a lot of guesses! Are you Sure you want that many??? (yes or no)").lower()
        if lots=="yes":
            allowed_guesses=allowed_guesses
        elif lots=="no":
            lots_sec=int(input("OK! Choose a number less than 12 please!"))
            if lots_sec>12:
                print("That's still greater than 12! I'll give you 6 guesses.")
                allowed_guesses=6
            else:
                allowed_guesses=lots_sec
        else:
            lots_sec=int(input("Choose a number less than 12 please!"))
            if lots_sec>12:
                print("That's still greater than 12! I'll give you 6 guesses.")
                allowed_guesses=6
            else:
                allowed_guesses=lots_sec
    else:
        pass
    if allowed_guesses<=0:
        second_chance=int(input("That's a non-positive! Please choose a positive number."))
        if second_chance<=0:
            print("):")
            allowed_guesses=second_chance
        elif 0<second_chance<12:
            allowed_guesses=second_chance
        elif second_chance>12:
            lots=input("That's a lot of guesses! Are you Sure you want that many??? (yes or no)").lower()
            if lots=="yes":
                allowed_guesses=allowed_guesses
            elif lots=="no":
                lots_sec=int(input("OK! Choose a number less than 12 please!"))
                if lots_sec>12:
                    print("That's still greater than 12! I'll give you 6 guesses.")
                    allowed_guesses=6
                else:
                    allowed_guesses=lots_sec
            else:
                lots_sec=int(input("Choose a number less than 12 please!"))
                if lots_sec>12:
                    print("That's still greater than 12! I'll give you 6 guesses.")
                    allowed_guesses=6
                else:
                    allowed_guesses=lots_sec
    guesses=0
    secret_word=choose_secret_word()
    guess_list=[]
    color_list=[]
    while guesses<allowed_guesses:
        guess=get_player_guess(all_words,5)
        guess_list.append(guess)
        color_list.append(get_letter_colors(guess,secret_word))
        display_board(guess_list,color_list,5,allowed_guesses)
        guesses+=1
        if color_list==[['green', 'green', 'green', 'green', 'green']]:
            print("You won!")
            break
    if color_list!=[['green', 'green', 'green', 'green', 'green']]:
        print("Sorry, you lost. The word was:", secret_word)
    again=input("Would you like to play again? (yes or no)").lower()
    if again=="yes".lower():
        new_game()
    elif again=="no".lower():
        print("OK! Thanks for playing Wyattrle!")
    else:
        print("Thanks for playing Wyattrle!")

def chosen_word_game(secret_word):
    allowed_guesses=int(input("How many guesses do you want?" ))
    if allowed_guesses>12:
        lots=input("That's a lot of guesses! Are you Sure you want that many??? (yes or no)").lower()
        if lots=="yes":
            allowed_guesses=allowed_guesses
        elif lots=="no":
            lots_sec=int(input("OK! Choose a number less than 12 please!"))
            if lots_sec>12:
                print("That's still greater than 12! I'll give you 6 guesses.")
                allowed_guesses=6
            else:
                allowed_guesses=lots_sec
        else:
            lots_sec=int(input("Choose a number less than 12 please!"))
            if lots_sec>12:
                print("That's still greater than 12! I'll give you 6 guesses.")
                allowed_guesses=6
            else:
                allowed_guesses=lots_sec
    else:
        pass
    if allowed_guesses<=0:
        second_chance=int(input("That's a non-positive! Please choose a positive number."))
        if second_chance<=0:
            print("):")
            allowed_guesses=second_chance
        elif 0<second_chance<12:
            allowed_guesses=second_chance
        elif second_chance>12:
            lots=input("That's a lot of guesses! Are you Sure you want that many??? (yes or no)").lower()
            if lots=="yes":
                allowed_guesses=allowed_guesses
            elif lots=="no":
                lots_sec=int(input("OK! Choose a number less than 12 please!"))
                if lots_sec>12:
                    print("That's still greater than 12! I'll give you 6 guesses.")
                    allowed_guesses=6
                else:
                    allowed_guesses=lots_sec
            else:
                lots_sec=int(input("Choose a number less than 12 please!"))
                if lots_sec>12:
                    print("That's still greater than 12! I'll give you 6 guesses.")
                    allowed_guesses=6
                else:
                    allowed_guesses=lots_sec
    guesses=0
    guess_list=[]
    color_list=[]
    while guesses<allowed_guesses:
        guess=get_player_guess(all_words,5)
        guess_list.append(guess)
        color_list.append(get_letter_colors(guess,secret_word))
        print(color_list)
        display_board(guess_list,color_list,5,allowed_guesses)
        guesses+=1
        if color_list==[['green', 'green', 'green', 'green', 'green']]:
            print("You won!")
            break
    if color_list!=[['green', 'green', 'green', 'green', 'green']]:
        print("Sorry, you lost. The word was:", secret_word)
    again=input("Would you like to play again? (yes or no)").lower()
    if again=="yes".lower():
        new_game()
    elif again=="no".lower():
        print("OK! Thanks for playing Wyattrle!")
    else:
        print("Thanks for playing Wyattrle!")

def new_game():
    choice=input("Would you like a random word, or would you like to choose one for a friend? (answer with the words random or choose)").lower()
    if choice=="random".lower():
        random_game()
    elif choice=="choose".lower():
        chosen=input("Quietly, what is the secret word? Remember: five letters!")
        if len(chosen)==5 and chosen in all_words:
            print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n OK, its saved! Don't show the other person the word!")
            chosen_word_game(chosen)
        elif len(chosen)!=5:
            print("Thats the wrong number of letters! If you want to choose the word please reset the game.")
        elif len(chosen)==5 and chosen not in all_words:
            print("That word is not in the list! If you want to choose the word please reset the game.")
    else:
        print("Sorry, I'm not sure what you said there, here's the random word game:")
        random_game()

new_game()