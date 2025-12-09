
import random

def uc6():
    position = 0
    dice_count = 0
    print("Use Case 6: Count dice rolls + show positions")

    while position != 100:
        dice = random.randint(1, 6)
        option = random.choice(["No Play", "Ladder", "Snake"])
        dice_count += 1

        print(f"Roll #{dice_count} -> Dice: {dice} | Option: {option}")

        if option == "Ladder":
            if position + dice <= 100:
                position += dice
        elif option == "Snake":
            position -= dice
            if position < 0:
                position = 0

        print(f"Position after roll {dice_count}: {position}")

    print("Player reached exact 100!")
    print(f"Total dice rolls: {dice_count}")

if __name__ == "__main__":
    uc6()
