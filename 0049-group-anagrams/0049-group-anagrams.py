class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d={}
        for i in strs:
            sort=''.join(sorted(i))
            if sort in d.keys():
                d[sort].append(i)
            else:
                d[sort]=[i]
        return list(d.values())