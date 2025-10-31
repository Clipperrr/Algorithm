def build_next(s:str):
    next = [0] * len(s)
    i, j = 1, 0
    while i < len(s):
        if s[i] == s[j]:
            j += 1
            next[i] = j
            i += 1
        else:
            if j > 0:
                j = next[j - 1]
            else:
                next[i] = 0
                i += 1
    return next



def maxCommonString(s:str) -> str:
    next = build_next(s)
    maxPos = len(next) - 1
    maxCommonLen = int(len(next) / 3)
    while maxPos > maxCommonLen and maxPos < next[maxPos]:

        maxPos = next[maxPos] - 1
        print(maxPos)
    # while True:
    s_suffix = s[:maxPos + 1]
    next_suffix = build_next(s_suffix)
    print(next_suffix)
    # while maxPos >= 2 * next[maxPos] - 1 and next[maxPos] != 0:
    #     end = min(maxPos + 1, len(next) - next[maxPos])
    #     for i in range(next[maxPos], end):
    #         print(maxPos, i)
    #         if next[i] == next[maxPos]:
    #             return s[:next[maxPos]]
    #     maxPos = next[maxPos] - 1
    # return "Just a genetic anomaly"
#s = input()
s = "AGAAGA"
print(build_next(s))
print(maxCommonString(s))

