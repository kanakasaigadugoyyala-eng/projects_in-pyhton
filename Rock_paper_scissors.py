import random
choices=["rock","paper","scissors"]
user_score=0
computer_score=0
rounds=int(input("enter the number of rounds do you want to play:"))
for i in range(rounds):
    print("\nRound:",i+1)
    
    user=input("Enter your choice rock,paper,scissors:").lower()
    computer=random.choice(choices)
    print("you choice the",user)
    print("computer choice the",computer)


    if(user==computer):
      print("its tie")
    
    elif(user=="rock"and computer=="scissors"):
       print("you won the match ")
       user_score +=1
    elif (user=="scissors "and commputer=="paper")or \
       (user=="paper"and computer=="rock"):
        print("you won the match")
        user_score +=1
    elif user in choices:
       print("computer won you lose the match better try next time")
       computer_score +=1
    else:
      print("invalid choice!")
    
print("\nFInal score")
print("You:",user_score)
print("computer:",computer_score)
  
if(user_score>computer_score):
        print("🏆 You are winner ")
        
elif(computer_score>user_score):
      print("Computer won the match")
else :
        print("ITs a draw")
