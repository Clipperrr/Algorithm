class Trie:
    def __init__(self):
        self.left = None
        self.right = None

def findMaxXOR(nums: list[int]) -> int:
    root = Trie()
    high_bit = max(nums).bit_length() - 1

    def add(num: int):
        current = root
        for i in range(high_bit, -1, -1):
            bit = (num >> i) & 1
            if bit == 0:
                if not current.left:
                    current.left = Trie()
                current = current.left
            else:
                if not current.right:
                    current.right = Trie()
                current = current.right

    def check(num: int) -> int:
        current = root
        summ = 0
        for i in range(high_bit, -1, -1):
            bit = (num >> i) & 1
            if bit == 0:
                if current.right:
                    current = current.right
                    summ = (summ << 1) + 1
                else:
                    current = current.left
                    summ = summ << 1
            else:
                if current.left:
                    current = current.left
                    summ = (summ << 1) + 1
                else:
                    current = current.right
                    summ = summ << 1
        return summ

    x = 0
    for num in nums:
        add(num)
        x = max(x, check(num))
    return x

n = input()
nums = list(map(int,input().split()))
print(findMaxXOR(nums))