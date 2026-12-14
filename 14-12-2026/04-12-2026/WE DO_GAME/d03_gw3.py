
game_title = "Snakes and Ladders"

print(game_title)
print("Two players race to square 100")


first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

print("\nSetup and rolls")

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

print("Matchup:", first_player_name, "vs", second_player_name)


player_position = 0
computer_position = 0

print("\nStarting positions")
print(first_player_name, ":", player_position)
print(second_player_name, ":", computer_position)


GOAL_SQUARE = 100
print("Goal square:", GOAL_SQUARE)


active_side = first_player_name
print("Next turn:", active_side)


player_roll = int(input(f"Enter {first_player_name}'s die [1-6]: "))

if player_position == 0:
    if player_roll == 1:
        player_position = 1
        print(f"{first_player_name} enters: 0 -> 1")


