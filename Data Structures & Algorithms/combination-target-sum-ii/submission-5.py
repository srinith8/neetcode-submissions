from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        candidates.sort()  # Enables early break when candidate > remaining

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path[:])
                return

            for i in range(start, len(candidates)):
                if candidates[i] > remaining:
                    break  # All subsequent elements are also too large
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                path.append(candidates[i])                 # 1. Choose
                backtrack(i+1, remaining - candidates[i])    # 2. Explore (pass `i` to reuse)
                path.pop()                                 # 3. Unchoose

        backtrack(0, target)
        return result