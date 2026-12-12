class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        count=Counter(nums)
        for i in count:
            if count[i]>2:
                return False
        return True