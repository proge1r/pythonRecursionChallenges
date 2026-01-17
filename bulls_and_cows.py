# 2 Написать игру "Быки и коровы". Программа "загадывает" четырехзначное число, и игрок должен угадать его.
# После ввода пользователем числа программа сообщает, сколько цифр числа угадано (быки) и сколько цифр
# угадано и стоит на нужном месте (коровы). После отгадки числа на экран необходимо вывести количество
# попыток сделанных пользователем. В программе нужно использовать рекурсию.


import random

def generate_secret_number():
    digits = list(range(10))
    random.shuffle(digits)
    if digits[0] == 0:
        digits[0], digits[1] = digits[1], digits[0]
    return digits[:4]

def check_guess(secret, guess):
    bulls = 0
    cows = 0
    for i in range(len(guess)):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1
    return bulls, cows

def play_game(secret, attempts=1):
    user_input = input(f"Attempt {attempts}. Enter a 4-digit number: ")
    
    if len(user_input) != 4 or not user_input.isdigit():
        print("Please enter exactly 4 digits!")
        return play_game(secret, attempts)
    
    guess = [int(d) for d in user_input]
    
    bulls, cows = check_guess(secret, guess)
    
    if bulls == 4:
        print(f"Congratulations! You won in {attempts} attempts!")
        return
    else:
        print(f"Results: {bulls} Bulls, {cows} Cows")
        return play_game(secret, attempts + 1)

print("Welcome to Bulls and Cows!")
secret_num = generate_secret_number()

play_game(secret_num)
