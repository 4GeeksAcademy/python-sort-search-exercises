scores = [70, 95, 88, 40, 88]


def top_scores(scores, count):
    return sorted(scores, reverse=True)[:count]


print(top_scores(scores, 3))
print(scores)
