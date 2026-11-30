def player(prev_play, opponent_history=[]):
    counter = {'R': 'P', 'P': 'S', 'S': 'R'}

    if prev_play:
        opponent_history.append(prev_play)

    prediction = None
    history = opponent_history
    max_length = min(10, len(history) // 2)

    for length in range(max_length, 0, -1):
        pattern = history[-length:]

        for i in range(len(history) - length - 1, -1, -1):
            if history[i:i + length] == pattern:
                prediction = history[i + length]
                break

        if prediction:
            break

    if prediction is None:
        recent = history[-10:]
        if recent:
            prediction = max(set(recent), key=recent.count)
        else:
            prediction = 'R'

    return counter[prediction]
    