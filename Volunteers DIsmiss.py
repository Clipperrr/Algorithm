def DP(i, j, extra):
    if i > j:
        return 0

    if (i, j, extra) in mem:
        return mem[(i, j, extra)]

    max_score = (extra + 1)**2 + DP(i+1, j, 0)

    for k in range(i + 1, j + 1):
        if nums[k] == nums[i]:
            max_score = max(max_score, DP(i+1, k-1, 0) + DP(k, j, extra + 1))

    mem[(i, j, extra)] = max_score
    return max_score

nums = eval(input('volunteers = '))
mem = {}
max_score = DP(0, len(nums) - 1, 0)
print(max_score)