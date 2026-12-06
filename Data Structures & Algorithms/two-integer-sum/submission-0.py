class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i,n in enumerate(nums):
            need = target - n
            if need in seen:
                return [seen[need], i]
            seen[n] = i

nums = [3,4,5,6]
target = 7
test = Solution().twoSum(nums, target)
print(test)