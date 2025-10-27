pattern1 = [1, 2, 3, 4, 5]
pattern2 = [5, 4, 3, 2, 1]

nested_list = [
    [a, b, "P1" if a > b else "P2" if a < b else "EQ"]
    for a, b in zip(pattern1, pattern2)
]

print(nested_list)
