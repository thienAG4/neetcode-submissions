class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        indexes = {}
        for i in strs:
            a = "".join(sorted(i))
            if a not in indexes:
                indexes[a] = [i]
            elif a in indexes:
                indexes[a].append(i)
        return list(indexes.values())

strs=["act","pots","tops","cat","stop","hat"]
print(Solution().groupAnagrams(strs))