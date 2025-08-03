def player(prev_play, opponent_history=[]):
    # Save the opponent's move history
    if prev_play:
        opponent_history.append(prev_play)

    # If we don't have enough data, play "R"
    if len(opponent_history) < 3:
        return "R"

    # Count the frequency of R, P, S in opponent's history
    from collections import Counter
    counter = Counter(opponent_history)
    most_common = counter.most_common(1)[0][0]

    # Counter their most common move
    ideal_response = {"R": "P", "P": "S", "S": "R"}
    return ideal_response[most_common]
