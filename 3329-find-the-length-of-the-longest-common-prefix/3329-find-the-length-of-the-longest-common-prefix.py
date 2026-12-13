class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefix={}

        for num in arr1:
            strNum=str(num)
            curPrefix=""
            for ch in strNum:
                curPrefix+=ch
                prefix[curPrefix]=prefix.get(curPrefix, 0) + 1
        
        maxLen=0

        for num in arr2:
            strNum=str(num)
            curPrefix=""
            for ch in strNum:
                curPrefix+=ch
                if curPrefix in prefix:
                    maxLen=max(maxLen, len(curPrefix))
                    
        return maxLen