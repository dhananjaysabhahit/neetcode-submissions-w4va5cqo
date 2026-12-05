class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        if not nums:
            return nums

        n = len(nums)

        temp = []
        def dfs(i):
            if i>=n:
                res.append(temp.copy())
                return
            
            temp.append(nums[i])
            dfs(i+1)
            temp.remove(nums[i])
            dfs(i+1)
        
        dfs(0)
        return res



        

