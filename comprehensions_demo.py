# Pair names & scores, then filter and rank
names = ["ada", "grace", "linus", "guido"]
scores = [96, 88, 72, 91]

# List comprehension with zip(..., strict=True)
passed = [
    (name.title(), score)
    for name, score in zip(names, scores, strict=True)
    if score >= 85
]

# Dict & set comprehensions
gradebook = {name: score for name, score in passed}
tiers = {"A" if score >= 90 else "B" for _, score in passed}

# lambda + sorted(key=..., reverse=True)
ranked = sorted(passed, key=lambda item: item[1], reverse=True)

# Clean leaderboard output with enumerate()
for rank, (name, score) in enumerate(ranked, start=1):
    print(f"{rank}. {name}: {score}")
print("Gradebook:", gradebook)
print("Tiers:", sorted(tiers))
