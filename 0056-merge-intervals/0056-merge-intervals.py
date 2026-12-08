class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        merged=[]

        prev=intervals[0]
        for i in intervals[1:]:
            if prev[1]>=i[0]:
                prev[1]=max(prev[1], i[1])
            else:
                merged.append(prev)
                prev=i
        merged.append(prev)
        return merged