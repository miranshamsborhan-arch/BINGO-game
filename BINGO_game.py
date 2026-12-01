import random

min_number=0
max_number=10
max_guess_Count=3

def generate_random_num():
    return random.randint(min_number,max_number)

def get_usernumber():
    print(f"pick number between :{min_number} and {max_number}")
    while True:
        try:
            user_input=int(input("enter your number:"))

        except ValueError:
         print("please enter a valid number")

        else:
            return user_input
def check_guess_num(user_input,random_num):
    return user_input==random_num


def main():
    random_num=generate_random_num()
    guess_count=max_guess_Count
    
    while guess_count>0:
        user_input=get_usernumber()
        if check_guess_num(user_input,random_num):
            print("your guess is ok")
            break
        guess_count-=1

    else:
        print("you couldn't guess number ,you run out at game")

main()