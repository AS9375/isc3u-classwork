team = "Toronto Blue Jays"  # Assigns the string "Toronto Blue Jays" to the variable 'team', representing the name of the baseball team.
current_date = "July 18, 2021 "  # Assigns the string "July 18, 2021 " to the variable 'current_date', representing the date of the current statistics.
player = "Vladimir Guerrero Jr."  # Assigns the string "Vladimir Guerrero Jr." to the variable 'player', representing the name of the baseball player being analyzed.
home_runs_to_date = 31  # Assigns the integer 31 to the variable 'home_runs_to_date', representing the number of home runs the player has hit so far in the season.
games_played = 88  # Assigns the integer 88 to the variable 'games_played', representing the number of  games the player has played in the season.
total_season_games = 162  # Assigns the integer 162 to the variable 'total_season_games', representing the total number of games in a Major League Baseball season.
home_run_record = 73  # Assigns the integer 73 to the variable 'home_run_record', representing the current MLB record for the most home runs in a single season.

games_remaining = total_season_games - games_played  # Calculates the number of games remaining in the season by subtracting 'games_played' from 'total_season_games' and assigns the result to the variable 'games_remaining'.
home_runs_per_game = round(home_runs_to_date / games_played, 2)  # Calculates the average number of home runs per game by dividing 'home_runs_to_date' by 'games_played' and assigns the result to the variable 'home_runs_per_game'.
projected_home_runs = round(home_runs_per_game * total_season_games, 2)  # Projects the total number of home runs the player will hit in the season by multiplying 'home_runs_per_game' by 'total_season_games' and assigns the result to the variable 'projected_home_runs'.
can_break_record = projected_home_runs > home_run_record  # Evaluates whether the projected home runs exceed the current record and assigns the boolean result (True or False) to the variable 'can_break_record'.

# you might have dont these gaps in your code to first assign vaiables with strings and inegers
# then you put a section to calculate more variables that will be used in the print statements
# in the third section you have the print statements that will display the information to the user


print(f"{player} of the {team}")  # Prints a formatted string that includes the player's name and the team they play for.  
print(f"currently has {home_runs_to_date} home runs as of {current_date}.")  # Prints a formatted string that shows the number of home runs the player has hit and the current date.
print(f"The current MLB record for the most home runs in a season is {home_run_record }.")  # Prints a formatted string that displays the current MLB record for home runs in a season.
print(f" With {games_remaining} games remaining and an average of {home_runs_per_game:.2f} home runs per game,")  # Prints a formatted string that shows the number of games remaining and the average home runs per game, formatted to two decimal places.
print(f"it is {can_break_record} that he is on pace to break the record")  # Prints a formatted string that indicates whether the player is on pace to break the home run record, based on the boolean value of 'can_break_record'.
print(f"{player} is projected to hit {projected_home_runs:.2f} home runs this season.")  # Prints a formatted string that shows the projected total number of home runs the player is expected to hit in the season, formatted to two decimal places.      

# answering questions number 4 -- because both are int not float they dont have decmials.
