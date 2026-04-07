def common_no():
    a = [1, 2, 3]
    b = [2, 3, 4]

    common = list(set(a) & set(b))
    print(common)

common_no()