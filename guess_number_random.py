import random
num = random.randint(1,100)
print("the computer choose the number now you have to guess the number what computer chooses")
turn=0
while True:
    guess=int(input("enter your guesss between the range 1 to 100:"))
    if guess==num:
        print("Congratuaaltions you have guessed the correct number")
        break
    elif guess>num:
        print("you guess the number is greater the computer choosen number")
        turn=turn+1
    elif guess<num:
        print("you guess number id less than the computer choosen number")
        turn=turn+1
    elif guess<1 and guess>100:
        print("you have choosen the number out of range pls choode between 1 to 100")

print("you have guessed the number in",turn,"turns")
   
