class Solution:
    def isValid(self, s: str) -> bool:
        match={'(':')','[':']', '{':'}'}
        stack=[]

        for i in s:
            if i in match:
                stack.append(i)
            else:
                if not stack or  match[stack.pop()]!=i:
                    return False
        return len(stack)==0