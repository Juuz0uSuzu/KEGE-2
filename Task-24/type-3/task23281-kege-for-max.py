# with open(r'..\files\24_23281.txt') as file:
#     data = file.readline()
#
# ans = cnt_Y = l = 0
# for r in range(len(data)):
#     if data[r] == 'Y':
#         cnt_Y += 1
#     while cnt_Y == 81:
#         if data[l] == 'Y':
#             cnt_Y -= 1
#         l += 1
#     if cnt_Y == 80 and data[l:r + 1].count('2025') >= 90:
#         ans = max(ans, r - l + 1)
# print(ans)

# def solve():
#     with open(r'..\files\24_23281.txt') as file:
#         data = file.readline().strip()
#     ans = cnt_Y = cnt_2025 = l = 0
#     for r, ch in enumerate(data):
#         if ch == 'Y':
#             cnt_Y += 1
#             while cnt_Y > 80:
#                 ch_l = data[l]
#                 if ch_l == 'Y':
#                     cnt_Y -= 1
#                 elif ch_l == '2' and r - l >= 3 and data[l:l + 4] == '2025':
#                     cnt_2025 -= 1
#                 l += 1
#         elif ch == '5' and r - l >= 3 and data[r - 3:r + 1] == '2025':
#             cnt_2025 += 1
#         if cnt_Y == 80 and cnt_2025 >= 90:
#             cur = r - l + 1
#             if cur > ans:
#                 ans = cur
#     print(ans)
# solve()

# from itertools import accumulate, repeat
# from operator import sub
# def solve():
#     with open(r'..\files\24_23281.txt', 'rb') as file:
#         parts = file.readline().strip().split(b'Y')
#     if len(parts) <= 80:
#         print(0)
#         return
#     p_len = list(accumulate(map(len, parts), initial=0))
#     p_cnt = list(accumulate(map(bytes.count, parts, repeat(b'2025')), initial=0))
#     ans = max(
#         (
#             l
#             for l, c in zip(map(sub, p_len[81:], p_len), map(sub, p_cnt[81:], p_cnt))
#             if c >= 90
#         ),
#         default=-80,
#     ) + 80
#     print(ans)
# solve()