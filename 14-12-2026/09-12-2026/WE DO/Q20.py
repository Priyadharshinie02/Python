p1 = int(input("Player 1 starting position: "))
p2 = int(input("Player 2 starting position: "))
turn = 1
while p1 != 20 and p2 != 20:
 if turn == 1:
  dice = int(input("Player 1 roll (1-6): "))
  if p1 == 0:
   if dice == 1:
    p1 = 1
else:
 if p1 + dice <= 20:
  p1 += dice
  print(f"\\rPlayer 1: {p1} | Player 2: {p2} ", end="", flush=True)
  if p1 == 20:
   print("\\nPlayer 1 wins!")
   break
  turn = 2
  else:
 dice = int(input("Player 2 roll (1-6): "))
 if p2 == 0:
 if dice == 1:
 p2 = 1
 else:
 if p2 + dice <= 20:
 p2 += dice
 print(f"\\rPlayer 1: {p1} | Player 2: {p2} ",
 end="", flush=True)
 if p2 == 20:
 print("\\nPlayer 2 wins!")
 break
 turn = 1
