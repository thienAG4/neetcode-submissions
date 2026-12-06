class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = "".join(sorted(s))
        b = "".join(sorted(t))
        if a == b:
            return True
        return False

test = Solution()
s = "racecar"
t = "carrace"
print(test.isAnagram(s,t))

s = "jar"
t = "jam"
print(test.isAnagram(s,t))