import random

def uc7_two_player_game():
    pos1 = 0
    pos2 = 0
    dice_count1 = 0
    dice_count2 = 0
    current_player = 1

    print("Use Case 7: Two Player Game -alternate turns")

    while pos1 != 100 and pos2 != 100:
        dice = random.randint(1, 6)
        option = random.choice(["No Play", "Ladder", "Snake"])

        if current_player == 1:
            dice_count1 += 1
            print(f"\nPlayer 1 turn | Roll #{dice_count1}")
            print(f"Dice: {dice} | Option: {option}")

            if option == "Ladder":
                if pos1 + dice <= 100:      
                    pos1 += dice
            elif option == "Snake":
                pos1 -= dice
                if pos1 < 0:               
                    pos1 = 0

            print(f"Player 1 position: {pos1}")
            if pos1 != 100:
                current_player = 2

        else:  
            dice_count2 += 1
            print(f"\nPlayer 2 turn | Roll #{dice_count2}")
            print(f"Dice: {dice} | Option: {option}")

            if option == "Ladder":
                if pos2 + dice <= 100:     
                    pos2 += dice
            elif option == "Snake":
                pos2 -= dice
                if pos2 < 0:                
                    pos2 = 0

            print(f"Player 2 position: {pos2}")
            if pos2 != 100:
                current_player = 1

    if pos1 == 100:
        print("\n Player 1 wins!")
    else:
        print("\n Player 2 wins!")

    print(f"Total dice rolls -> Player 1: {dice_count1}, Player 2: {dice_count2}")

if __name__ == "__main__":
    uc7_two_player_game()
