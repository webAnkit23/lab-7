pattern1 = [-12, -9, 5, 15, 100]
pattern2 = [-10, -8, 6, 14, 102]

result = [b if a < b else a for a, b in zip(pattern1, pattern2)]
print(result)
