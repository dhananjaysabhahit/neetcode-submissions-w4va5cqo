class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        # solution 1 - brute force dfs
        # res = []
        # n = len(nums)
        # def dfs(i,curList,total):
        #     if total==target:
        #         res.append(curList.copy())
        #         return

        #     if i >= n or total>target:
        #         return

        #     curList.append(nums[i])
        #     dfs(i,curList,total+nums[i])
        #     curList.pop()
        #     dfs(i+1,curList,total)


        # dfs(0,[],0)
        # return res

        # solution 2 optimal dfs
        res  =[]
        nums.sort()
        
        def dfs(i,curList,total):
            if total == target:
                res.append(curList.copy())
                return

            for j in range(i,len(nums)):
                if total + nums[j]> target:
                    return
                curList.append(nums[j])
                dfs(j,curList,total+nums[j])
                curList.pop()
        
        dfs(0,[],0)
        return res

            




            