class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        # solution 1 - 
        # n = len(candidates)
        # res = []

        # def dfs(i,curList,total):
        #     if target == total:
        #         res.append(curList)
        #         return

        #     if total > target or i >= n:
        #         return

        #     curList.append(candidates[i])
        #     dfs(i+1,curList,total+candidates[i])
        #     curList.pop()
        #     dfs(i+1,curList,total)
        
        # dfs(0,[],0)

        # return res
        

        # solution 2 - optimal 
        res =  []

        candidates.sort()
        n = len(candidates)

        def dfs(i,curList,total):
            if total == target:
                res.append(curList.copy())
                return
            
            if i>=n or total+candidates[i]>target:
                return
            
            curList.append(candidates[i])
            dfs(i+1,curList,total+candidates[i])
            curList.pop()
            while i+1<n and candidates[i]==candidates[i+1]:
                i+=1
            dfs(i+1,curList,total)
        
        dfs(0,[],0)
        return res

        