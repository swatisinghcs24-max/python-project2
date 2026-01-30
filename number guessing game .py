import random
def number_guessing_game():
    print("Welcome to the number guessing game.")
    print("I'm thinking of a number in between 1 to 100.")

    
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = input("Enter your guess :-")

        if not guess.isdigit():
            print("Please enter a valid number.")
            continue
        guess = int(guess)
        attempts += 1 

        if guess < secret_number:
            print (" Too low ! try again")
        elif guess > secret_number:
            print("Too high ! try again.")
        else:
            print("Congratulation !  You guessed it in {attempts} tries.")
            break

number_guessing_game()