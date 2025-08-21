'''题目
#给定一个整数的数组nums，返回相加为target的两个数字的索引值。
#假设每次输入都只有一个答案，并且不会使用同一个元素两次。
Given nums = [2, 7, 11, 15], target = 9,
Because nums[0] + nums[1] = 2 + 7 = 9,
return [0, 1].
'''

'''
#江自己写的
nums = [2,7,11,15]
target = 9
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[i] + nums[j] == target and i != j:
            print("["+str(i)+","+str(j)+"]")
    break
'''

#参考答案的算法用法
def twoSum(nums, target):
    if len(nums) <= 1:
        return False
    buff_dict = {}
    for i in range(len(nums)):
        if nums[i] in buff_dict:
            return [buff_dict[nums[i]], i]
        else:
            buff_dict[target - nums[i]] = i

a = twoSum(nums=[2,7,11,15],target=9)
print(a)

