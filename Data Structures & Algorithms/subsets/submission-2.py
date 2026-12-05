class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        # solution 1
        # res = []
        # if not nums:
        #     return nums

        # n = len(nums)

        # temp = []
        # def dfs(i):
        #     if i>=n:
        #         res.append(temp.copy())
        #         return
            
        #     temp.append(nums[i])
        #     dfs(i+1)
        #     temp.pop()
        #     dfs(i+1)
        
        # dfs(0)
        # return res

        # solution 2
        res = [[]]

        for num in nums:
            res += [[num]+subset for subset in res]
        return res



        

