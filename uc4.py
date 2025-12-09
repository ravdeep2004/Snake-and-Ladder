import random

def uc4():
    position = 0
    print("Use Case 4: Repeat till 100, reset below 0")

    while position < 100:  
        dice = random.randint(1, 6)
        option = random.choice(["No Play", "Ladder", "Snake"])

        print("Dice:", dice, "| Option:", option)

        if option == "Ladder":
            position += dice          
        elif option == "Snake":
            position -= dice         
            if position < 0:          
                position = 0

        print("Position:", position)

    print("🎉 Player reached 100 (UC4)")

if __name__ == "__main__":
    uc4()
