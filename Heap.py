def left(i):
    return 2*i

def right(i):
    return 2*i + 1

def parent(i):
    return int(i / 2)

def max_heapify(A, i):
    l = left(i)
    r = right(i)
    if l < len(A) and A[l] > A[i]:
        max_val = l
    else:
        max_val = i
    if r < len(A) and A[r] > A[max_val]:
        max_val = r
    if max_val != i:
        A[i], A[max_val] = A[max_val], A[i]
        max_heapify(A, max_val)

def build_heap(nums, n):
    for i in range(n // 2, 0, -1):
        max_heapify(nums, i)

nums = [3,2,1,5,6,4]
n = len(nums)
nums.insert(0, 0)
k = 3
build_heap(nums, n)
for i in range(k-1):
    nums[-1], nums[1] = nums[1], nums[-1]
    print(nums)
    nums = nums[:-1]
    print(nums)
    max_heapify(nums, 1)
print(nums[1])
