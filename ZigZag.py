# num = [1, 10, 15, 5, 30, 25, 20]
num = list(map(int, input().split()))
n = len(num)
DPU = [1] * n
DPD = [1] * n
for i in range(1, n):
    if num[i] < num[i-1]:
        DPD[i] = DPU[i-1] + 1
        DPU[i] = DPU[i-1]
    elif num[i] > num[i-1]:
        DPU[i] = DPD[i-1] + 1
        DPD[i] = DPD[i-1]
print(DPU,DPD)
print(max(DPD[-1], DPU[-1]))