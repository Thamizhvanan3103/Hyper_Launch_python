def count_neg():
    a = [-1, 2, -3, 4]
    count = 0

    for n in a:
        if n < 0:
            count += 1

    print(count)

count_neg()