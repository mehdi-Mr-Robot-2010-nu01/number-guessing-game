import random 

def welcome():
    print("wlcome to this funny game, i hope you like it.")
    print("I will guess a number between 1 and 20 and")
    print("you have to guess it...")
    print("go go go...)
    print()


def finishe(number, count):
    print("Good game...!")
    print(f"my number was {number} and you found it in (yourself?) nope, you found it in {count} guesses")
    print()
    answer = input("Do you wnat to play again? {Y/ N}")
    if answer.upper() in  ['Y', 'YES', 'ARE']:
        return True
    else :
        return False

def win(computer_number, guess):
    return computer_number == guess


def get_a_guess():
    ans = input("What is your number ?")

    return int(ans)


def answer(computer, user):
    if computer > user :
        return "My number is larger"
    if computer < user :
        return "Ohh, your number is soo large, mine is smaller"
    
    return "Wow!... you won, good guess"


welcome()
continue_playng = True
while (continue_playng):

    # computer number betwwn 1 to 20
    computer_number = random.randint(1, 20)
    # start with a worng guess
    guess = 0

    count = 0

    while (not win(computer_number, guess)):
        guess = get_a_guess()
        count += 1
        print(answer(computer_number, guess))

    continue_playng = finishe(computer_number, count)
