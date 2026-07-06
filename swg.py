import random

'''
1 for snake
-1 for water
0 for gun
'''

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

user_score = 0
comp_score = 0
ties = 0

print("=========================================")
print("  Welcome to Snake, Water and Gun Game!  ")
print("=========================================")

while True:
    computer = random.choice([1, -1, 0])
    youstr = input("\nEnter your choice (s/w/g) or 'q' to quit: ").lower().strip()
    
    if youstr == 'q':
        break
        
    if youstr not in youDict:
        print("Invalid choice! Please choose 's', 'w', or 'g'.")
        continue
        
    you = youDict[youstr]
    
    print(f"You chose: {reverseDict[you]}")
    print(f"Computer chose: {reverseDict[computer]}")
    
    if computer == you:
        print("It's a Tie! 🤝")
        ties += 1
    else:
        if (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
            print("You Win! 🎉")
            user_score += 1
        else:
            print("You Lose! 😢")
            comp_score += 1

print("\n================ Scoreboard ===============")
print(f"  Your Score     : {user_score}")
print(f"  Computer Score : {comp_score}")
print(f"  Ties           : {ties}")
print("===========================================")
print("Thanks for playing! Stay secure.")
