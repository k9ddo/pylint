def parse(value):
    try:  # [no-try-else-return]
        result = int(value)
    except ValueError:
        return 0
    else:
        return result + 1
