import random

maxAtt=3
att=1

rNumber= random.randint(1,100)

while att<=3:
    print(f"\nYou have {maxAtt} chances left")
    guess = int(input("Guess the number between 1 to 100: "))

    if rNumber==guess:
        print("You won!")
        break
    elif rNumber<guess:
        print("Too high! try again")
    else:
        print("Too low! try again")
    
    att+=1
    maxAtt-=1

if att==4:
    print(f"Out of attempts. The correct number is {rNumber}.")

