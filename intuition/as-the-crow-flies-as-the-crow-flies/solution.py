def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    # return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
    
