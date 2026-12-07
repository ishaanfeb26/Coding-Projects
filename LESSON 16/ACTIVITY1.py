pip install random
import random
playing = True
number = str(random.randint(0, 9))

print("I will generate a number between 0 and 9. You have to guess it.")
print("The game ends when you get 1 hero!")
while playing:
    guess = input("Enter your guess: ")
    if number == guess:
        print("YOU WON!")
        print("The number was:" ,number)
        break
    else:
        print("TRY AGAIN!" \n)
       