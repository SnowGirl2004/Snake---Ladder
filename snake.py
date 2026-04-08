import random
import os
import time

# Snake and Ladder positions (board positions: 1-100)
SNAKES = {
    16: 6,
    47: 26,
    49: 11,
    56: 53,
    62: 19,
    64: 60,
    87: 24,
    93: 73,
    95: 75,
    98: 78
}

LADDERS = {
    1: 38,
    4: 14,
    9: 31,
    21: 42,
    28: 84,
    36: 44,
    51: 67,
    71: 91,
    80: 100
}


class Player:
    def __init__(self, name):
        self.name = name
        self.position = 0
        self.winner = False


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_board(p1, p2):
    """Print simplified board representation using the Player objects"""
    clear_screen()
    print("\n" + "=" * 50)
    print("🐍 SNAKE & LADDER GAME 🪜")
    print("=" * 50)
    print(f"Player 1 ({p1.name}): {'🔴' if p1.position > 0 else '⚪'} at {p1.position}")
    print(f"Player 2 ({p2.name}): {'🔵' if p2.position > 0 else '⚪'} at {p2.position}")
    print("=" * 50)


def roll_dice():
    """Roll a dice (1-6)"""
    return random.randint(1, 6)


def move_player(player, dice_roll):
    """Move player and handle snakes/ladders"""
    new_pos = player.position + dice_roll

    # Check board boundaries
    if new_pos > 100:
        print(f"Need {100 - player.position} to win, rolled {dice_roll}. Stay at {player.position}")
        return False

    print(f"{player.name} moves from {player.position} to {new_pos}")
    player.position = new_pos

    # Check for snake or ladder
    if player.position in SNAKES:
        snake_pos = SNAKES[player.position]
        print(f"🐍 Snake! Slide from {player.position} to {snake_pos}")
        player.position = snake_pos
    elif player.position in LADDERS:
        ladder_pos = LADDERS[player.position]
        print(f"🪜 Ladder! Climb from {player.position} to {ladder_pos}")
        player.position = ladder_pos

    # Check win condition
    if player.position == 100:
        player.winner = True
        return True

    return False


def play_game():
    # Initialize players
    p1_name = input("Enter Player 1 name: ") or "Player 1"
    p2_name = input("Enter Player 2 name: ") or "Player 2"

    player1 = Player(p1_name)
    player2 = Player(p2_name)
    current_player = player1

    clear_screen()
    print("🎮 Welcome to Snake & Ladder Game!")
    print("First to reach exactly 100 wins!")
    input("Press Enter to start...")

    turn = 1
    while True:
        print_board(player1, player2)

        # Roll dice
        dice = roll_dice()
        print(f"\nTurn {turn}: {current_player.name} rolls: 🎲 {dice}")
        time.sleep(1)

        # Move player
        won = move_player(current_player, dice)
        time.sleep(1)
        print_board(player1, player2)

        if won:
            print(f"\n🎉🏆 {current_player.name} WINS! 🏆🎉")
            print("Congratulations! You reached position 100!")
            break

        # Switch player
        current_player = player2 if current_player == player1 else player1
        turn += 1

        input("\nPress Enter for next turn...")


if __name__ == "__main__":
    print("🐍 SNAKE & LADDER GAME 🪜")
    print("Board: 1-100 | Snakes slide down | Ladders climb up")
    print("Roll dice and reach exactly 100 to win!")
    play_game()
