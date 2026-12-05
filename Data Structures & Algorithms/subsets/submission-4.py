class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start: int) -> None:
            result.append(path[:])  # Save current subset

            for i in range(start, len(nums)):
                path.append(nums[i])   # 1. Choose
                backtrack(i + 1)       # 2. Explore
                path.pop()             # 3. Unchoose
        backtrack(0)
        return result