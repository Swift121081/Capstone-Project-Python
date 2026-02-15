import random
attempts_list = []
def show_score():
    if len(attempts_list) <= 0:
        print("There is currently no high score, it's yours for th taking!")
    else:
        print("There current high score is {} attempts".format(min(attempts_list)))
def start_game():
    random_number = int(random.randint(1, 10))
    print("Hey There! Welcome to the game of guesses!")
    player_name = input("Enter your name: ")
    wanna_play = input("Hi, {}, would you like to play the guessing game? (Enter Yes/No): ".format(player_name))
    ## Where the show_score function USED to be
    attempts = 0
    show_score()
    while wanna_play.lower() == "yes":
        try:
            guess = input("Pick a number between 1 and 10 ")
            if int(guess) < 1 or int(guess) > 10:
                raise ValueError("Plese guess a number within the given range")
            if int(guess) == random_number:
                print("Congrats! You guesseds it right!")
                attempts += 1
                attempts_list.append(attempts)
                print("it took you {} attepts".format(attempts))
                play_again = input("Would you like to play again? (Enter Yes/No): ")
                attempts = 0
                show_score()
                random_number = int(random.randint(1, 10))
                if play_again.lower() == "no":
                    print("That's cool, have a nice day!")
                    break
            elif int(guess) < random_number:
                print("Your number is lower than Computer's number")
                attempts += 1
            elif int(guess) > random_number:
                print("Your number is higher than Computer's number")
                attempts += 1
        except ValueError as err:
            print("Oh!, that is not a valid value. Try again...")
            print("({})".format(err))
    else:
        print("That's cool, have a nice day!")
if __name__ == '__main__':
    start_game()