def greet(name):
    return f"Hello, {name.strip()}!"


def divide(a, b):
    return a / b


def average(scores):
    return sum(scores) / len(scores)


def format_scores(scores):
    return [f"{name}: {score:.1f}" for name, score in scores]


def top_scorer(scores):
    return max(scores)[0]


if __name__ == "__main__":
    scores = [("Alex", 85), ("Sam", 92), ("Jordan", 78)]

    print(greet("GitHub Agent"))
    print(divide(10, 2))
    print(average([85, 92, 78]))
    print(format_scores(scores))
    print(top_scorer(scores))
