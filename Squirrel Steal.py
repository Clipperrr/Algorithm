def DAC(nums):
    if len(nums) == 2:
        return max(nums[0], nums[1])
    if len(nums) == 1:
        return nums[0]

    return max(DAC(nums[:-1]), DAC(nums[:-2]) + nums[-1])

nums = eval(input('请输入：'))
if nums[-1] > nums[0]:
    print(DAC(nums[1:]))
else:
    print(DAC(nums[:-1]))