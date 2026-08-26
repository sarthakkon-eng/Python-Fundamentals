#Making a number guessing game.
import random
z = random.randint(1,100)
print("in this game u have to try to guess until u get the number im thinking of")
x = 1000
while x != z:
    x = int(input("enter a guess"))
    if x>z:
        print("you guessed too high")
    if x<z:
        print("you guessed too low")
print("you win")
