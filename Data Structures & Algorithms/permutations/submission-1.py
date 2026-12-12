class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result=[]
        used=[False]*len(nums)
        def backtrack(path:[int]):
            if len(path)==len(nums):
                result.append(path[:])
                return 
            #explore
            for i in range(len(nums)):
                if used[i]:
                    continue
                #choose
                used[i]=True
                path.append(nums[i])
                
                backtrack(path)
                #unchoose
                path.pop()
                used[i]=False
        backtrack([])
        return result


            
        