import random

def play_single_player_uc2():
    position = 0
    print("Snake and Ladder game ")
    print(f"Starting position: {position}")

    die_roll = random.randint(1, 6)
    print(f"Player rolled: {die_roll}")

    return position, die_roll

if __name__ == "__main__":
    pos, roll = play_single_player_uc2()
    print(f"Final position: {pos}, last die roll: {roll}")
