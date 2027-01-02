class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def dfs(opened, closed, path):
            if opened == closed == n:
                result.append(path)
                return

            if opened < n:
                dfs(opened + 1, closed, path + "(")

            if closed < opened:
                dfs(opened, closed + 1, path + ")")

        dfs(0, 0, "")
        return result