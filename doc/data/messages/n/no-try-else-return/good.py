def parse(value):
    try:
        result = int(value)
    except ValueError:
        return 0
    return result + 1
