def rock_paper_scissors(player1, player2):
    rules = {
        "Rock" : "Scissors",
        "Paper" : "Rock",
        "Scissors" : "Paper"
    }

    if player1 == player2:
        return "Tie"
    elif rules[player1] == player2:
        return "Player 1 wins"
    else:
        return "Player 2 wins"