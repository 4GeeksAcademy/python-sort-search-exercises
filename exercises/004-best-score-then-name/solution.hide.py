def ranking(players):
    return sorted(players, key=lambda player: (-player[1], player[0]))


print(ranking([("Tom", 70), ("Eva", 90), ("Ana", 70)]))
