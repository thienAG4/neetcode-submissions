class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for num, count in Counter(nums).items():
            if count > 1:
                return True
        return False
        
test = Solution()
a = [1, 2, 3, 3]
b = [1, 2, 3, 4]
test.hasDuplicate(a)
test.hasDuplicate(b)