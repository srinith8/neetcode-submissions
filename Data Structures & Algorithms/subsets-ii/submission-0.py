class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        path = []

        def backtrack(start: int) -> None:
            result.append(path[:])  # Save a shallow copy of the current subset

            for i in range(start, len(nums)):
                if i>start and nums[i]==nums[i-1]:
                    continue
                path.append(nums[i])   # 1. Choose
                backtrack(i + 1)       # 2. Explore
                path.pop()             # 3. Unchoose

        backtrack(0)
        return result  # Indented inside subsets()