import random

NO_PLAY = 0
LADDER = 1
SNAKE = 2

def play_single_player_uc3():
    # UC1
    position = 0
    print("Snake and Ladder game ")
    print(f"Starting position: {position}")

    # UC2
    die_roll = random.randint(1, 6)
    print(f"Player rolled: {die_roll}")

    # UC3
    option = random.randint(0, 2)  

    if option == NO_PLAY:
        print("Option: No Play -> stay at same position")
    elif option == LADDER:
        print("Option: Ladder -> move ahead by die roll")
        position += die_roll
    elif option == SNAKE:
        print("Option: Snake -> move back by die roll")
        position -= die_roll

    print(f"New position after UC3: {position}")
    return position, die_roll, option


if __name__ == "__main__":
    pos, roll, opt = play_single_player_uc3()
    print(f"Final position: {pos}, roll: {roll}, option: {opt}")
