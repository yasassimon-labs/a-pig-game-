import random 

def roll():
    min_value=1
    max_value=6

    #roll the die
    roll=random.randint(min_value,max_value)

    #return it to
    return roll

value=roll()
print (value)
#ask no:of players 
#continously asking till input the valid number
while True:
    players=input("enter no:of players (2-4):") # atleast 2 players needed to play the game
#converting valid number into integers 
    if players.isdigit():
        players=int(players)
        if 2<= players <=4:
            break # exit outside of the while 
        else:
            print("must be between 2 to 4 players")
    else:
            print("invalid try again")

print(players)
