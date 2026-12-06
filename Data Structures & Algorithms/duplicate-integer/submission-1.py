class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = []
        for i in nums:
            if i in count:
                return True
            else:
                count.append(i)
        return False   

test = Solution()
a = [1, 2, 3, 3]
b = [1, 2, 3, 4]
print(f"List {a}:",test.hasDuplicate(a))
print(f"List {b}:",test.hasDuplicate(b))