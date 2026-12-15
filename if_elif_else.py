team_a_points = 25
team_a_wins = 15

team_b_points = 20
team_b_wins = 16
# 1 since team a just one the program added one point on line 9 becuase of that both teams are at a tie.
# the elif and else are doint the next excetudtion code if teh one aboe it is false and it isnt working.

# when i pick the elif on the 13th line it chooses to output it because thta statement is also true. It does nto output when its elif since the if is areadly true and its already being outputed.

if team_a_points > team_b_points:
    print("Team A wins!")
    team_a_wins += 1
elif team_b_points > team_a_points:
    print("Team B wins!")
    team_b_wins += 1
else:
    print("Tie.")

if team_a_wins > team_b_wins:
    print("Team A has more wins than Team B.")
elif team_b_wins > team_a_wins:
    print("Team B has more wins than Team A.")
else:
    print("Both Teams A and B have the same number of wins.")