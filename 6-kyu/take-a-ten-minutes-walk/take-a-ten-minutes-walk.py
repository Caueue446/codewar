def is_valid_walk(walk):
    count_ns = 0
    count_we = 0
    for d in walk:
        if d == 'n':
            count_ns += 1
        elif d == 's':
            count_ns -= 1
        elif d == 'w':
            count_we += 1
        elif d == 'e':
            count_we -= 1
    if len(walk) == 10 and count_ns == 0 and count_we == 0:
        return True
    else:
        return False
    