class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix=strs[0]
        prefLen=len(prefix)

        for i in strs[1:]:
            while prefix != i[0:prefLen]:
                prefLen-=1
                if prefLen == 0:
                    return ""
                
                prefix = prefix[0:prefLen]

        return prefix