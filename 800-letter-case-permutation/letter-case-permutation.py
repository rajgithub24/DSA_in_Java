class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res = [""]
        for c in s:
            temp = []
            if c.isalpha():
                for o in res:
                    temp.append(o + c.lower())
                    temp.append(o + c.upper())
            else:
                for o in res:
                    temp.append(o + c)
            res = temp
        return res