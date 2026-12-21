values = [1, 2]
if values:  # [redundant-loop-guard]
    for value in values:
        print(value)
