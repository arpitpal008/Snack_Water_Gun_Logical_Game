import random
''' 
1 for a snack
-1 for a water
0 for gun
'''
computer=random.choice([-1,0,1])
youstr =input("Enter your choice: ")
yourDict ={
    "s":1,"w":-1,"g":0
}
reverseDict ={
    1:"snake",-1:"water",0:"gun"
}
you=yourDict[youstr]

print(f"you choose {reverseDict[you]}\n computer choose is {reverseDict[computer]}")

if computer==you:
    print("Its a draw")
else:
    if computer==-1 and you==1:
        print("You win!")

    elif computer==-1 and you==0:
        print("You lose!")

    elif computer==1 and you==-1:
        print("You lose!")

    elif computer==1 and you==0:
        print("You win!")
        
    elif computer==0 and you==1:
        print("You lose!")
        
    elif computer==0 and you==-1:
        print("You win!")
        
    else:
        print("Something Went Wrong")