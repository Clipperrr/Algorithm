import math
ages = [8,85,24,85,69]
cnt = [0] * 121
for age in ages:
    cnt[age] += 1
total_cnt = 0
for age_x, cnt_num in enumerate(cnt[15:]):
    age_x += 15
    if cnt[age_x] == 0:
        continue
    start = math.floor(0.5 * age_x + 7) + 1
    for i in range(start, age_x + 1):
        print(i)
        total_cnt += cnt[i]
        if cnt[i] != 0:
            print(i, cnt[i])