from string import printable as alph

for x in alph[1:35]:
    num_1 = int(f'6{x}QR{x}', 35)
    num_2 = int(f'{x}59SH', 35)
    num_3 = int(f'PH{x}69YW', 35)
    num = num_1 + num_2 + num_3
    s = str(num)
    max_cnt = 0
    best_u = 0
    for u in '0123456789':
        if s.count(u) >= max_cnt:
            max_cnt = s.count(u)
            best_u = int(u)
    if best_u != 0 and num % (best_u ** 2) == 0:
        print(x, num // (best_u ** 2))
