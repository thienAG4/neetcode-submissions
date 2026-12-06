class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        indexes = {}
        for word in strs:
            a = "".join(sorted(word))
            if indexes.get(a) == None:
                indexes[a] = [word]
            else:
                indexes[a].append(word)
        return list(indexes.values())

# strs=["act","pots","tops","cat","stop","hat"]
# print(Solution().groupAnagrams(strs))