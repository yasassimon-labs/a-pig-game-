import random


def roll():
    min_value = 1
    max_value = 6

    # roll the die
    roll = random.randint(min_value, max_value) 

    # return it to
    return roll


# ask no:of players
# continously asking till input the valid number
while True:
    players = input("enter no:of players (2-4):")  # atleast 2 players needed to play the game
    # converting valid number into integers
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break  # exit outside of the while
        else:
            print("must be between 2 to 4 players")
    else:
        print("invalid try again")

max_score = 50
player_scores = [0 for _ in range(players)]

while max(player_scores) < max_score:
    for player_idx in range(players):
        print("\nPlayer number", player_idx + 1, "turn has just started")
        print("Your total score is :",player_scores[player_idx]"\n") 
        current_score = 0

        while True:
            should_roll = input("would you like to roll(y)?")
            if should_roll.lower() != "y":  # converting every Y to lowercase..
                break
            value = roll()
            if value == 1:
                print("You've rolled one 1! Turn done!")
                current_score = 0
                break
            else:
                current_score += value
                print("You've rolled a:", value)

            print("Your score is:", current_score)

        player_scores[player_idx] += current_score
        print("Your total score is:", player_scores[player_idx]) 

max_score=max(player_scores)
winning_idx=player_scores.index(max_score)  
print("player number",winning_idx+1,
      "is the winner with the score of:",max_score)
