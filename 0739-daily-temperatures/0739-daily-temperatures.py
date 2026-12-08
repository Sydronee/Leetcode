class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answers=[0]*len(temperatures)
        stack=[]

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][-1]<temp:
                idx, _=stack.pop()
                answers[idx]=i-idx
            stack.append([i, temp])

        return answers