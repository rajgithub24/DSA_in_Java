class Solution:
    def solve(self, idx, total, brackets, result):
        if idx >= len(brackets):
            if total == 0:
                result.append("".join(brackets))
            return
        if total > len(brackets)//2:
            return
        elif total <0:
            return
        brackets[idx] = "("
        sum = total + 1
        self.solve(idx+1, sum, brackets, result)
        brackets[idx] = ")"
        sum = total - 1
        self.solve(idx+1, sum, brackets, result)
    def generateParenthesis(self, n: int) -> list[str]:
        brackets = ["0"]*(n*2)
        result = []
        self.solve(0, 0, brackets, result)
        return result