import random

def get_user():
    print('''Choose one:
    1 - Rock
    2 - Paper
    3 - Scissor''')

    choice = input('Enter your choice: ')

    while True:
        if choice == '1':
            return 'rock'
        elif choice == '2':
            return 'paper'
        elif choice == '3':
            return 'scissor'
        else:
            print('Please enter a valid choice.')
            choice = input('Enter your choice: ')


def get_computer():
    return random.choice(['rock', 'paper', 'scissor'])

def winner(user, computer):
    if user == computer:
        return "Its a tie!"
    elif ((user == 'rock' and computer == 'scissor')
          or (user == 'paper' and computer == 'scissor')
          or (user == 'scissor' and computer == 'paper')):
        return "You won!"
    else:
        return "Computer won!"


def play_game():
    print('Welcome to Rock, Paper, Scissor\n')
    user = get_user()
    computer = get_computer()
    print(f'Computer chose {computer}')

    result = winner(user, computer)

    print(result)

play_game()