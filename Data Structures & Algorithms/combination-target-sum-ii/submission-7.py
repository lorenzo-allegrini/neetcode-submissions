class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        candidates = sorted(candidates)

        def dfs(start, total):
            if total == target:
                result.append(path.copy())
                return
            
            if total > target:
                return
            
            for index in range(start, len(candidates)):
                if total + candidates[index] > target:
                    break
                if index > start and candidates[index] == candidates[index - 1]:
                    continue
                path.append(candidates[index])
                dfs(index + 1, total + candidates[index])
                path.pop()
    
        
        dfs(0,0)
        return result
        