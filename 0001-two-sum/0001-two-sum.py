class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        for i, num in (enumerate(nums)):
            if num in d.keys():
                return [i, d[num]]
            else:
                d[target-num]=i
