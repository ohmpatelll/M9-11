# Problem 2
# Allow the user to enter player names, hits, and at bats in a loop controlled by a sentinel value.
# A function computes and returns the batting average for each player.

# Function
def compute_batting_average(hits, at_bats):
    batting_avg = hits / at_bats
    return batting_avg

player_count = 0

response = input("Do you want to enter a player?: ")

while response == "Yes":

    # Collect player data 
    last_name = input("Enter player last name: ")
    hits = float(input("Enter number of hits: "))
    at_bats = float(input("Enter number of at bats: "))

    #Compute batting average
    batting_avg = compute_batting_average(hits, at_bats)

    # Count player
    player_count = player_count + 1

    # Result
    print("Name:", last_name)
    print("Batting Average:", batting_avg)
    print()
    response = input("Do you want to enter another player?: ")

# Total player count
print("Total Number of Players Entered:", player_count)
