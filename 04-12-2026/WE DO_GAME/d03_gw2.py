game_title = "Snakes and Ladders"

print(game_title)
print("Two players race to square 100")

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")

print("First Player:", first_player_name)
print("Second Player:", second_player_name)


player_die_value = int(input("Enter player die [1-6]: "))
print("Player roll:", player_die_value)

computer_die_value = int(input("Enter computer die [1-6]: "))
print("Computer roll:", computer_die_value)

print("\nSetup and rolls")

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

print("Player roll:", player_die_value)
print("Computer roll:", computer_die_value)

print("Matchup : ", first_player_name," vs ", second_player_name)

player_position=0
computer_position=0

print("Starting Positions")
print(first_player_name, " : ",player_position)
print(second_player_name, " : ",computer_position)

GOAL_SQUARE=100
print("Goal Square : ", GOAL_SQUARE)

active_side=first_player_name
print("Next turn : ", active_side)

print(f"Next turn: {first_player_name}(die {player_die_value}) ")
print(f"Following turn: {second_player_name}(die {computer_die_value})")

player_roll=int(input(f"Enter {first_player_name}'s roll [1-6]: "))
print("Enter the ",first_player_name," die ", player_roll)
print("Positions of Player ",first_player_name," : ",player_position+player_roll, "Moves to square 1")
print("Positions of player",second_player_name," : ",computer_position, "Moves to square 0")

if(player_position==0):
    if(player_roll==1):
        player_position=1
        print(f"{first_player_name} enters: 0->1")

print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

