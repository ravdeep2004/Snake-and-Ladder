
import random

def uc5():
    position = 0
    print("Use Case 5: Exact 100 with No Overshoot")

    while position != 100:
        dice = random.randint(1, 6)
        option = random.choice(["No Play", "Ladder", "Snake"])

        print("Dice:", dice, "| Option:", option)

        if option == "Ladder":
            
            if position + dice <= 100:
                position += dice
        elif option == "Snake":
            position -= dice
            
            if position < 0:
                position = 0
        

        print("Position:", position)

    print(" Player reached exact 100!")

if __name__ == "__main__":
    uc5()
