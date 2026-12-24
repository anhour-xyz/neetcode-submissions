class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        check = [False] * len(nums)
        res = []
        def dfs(i,cur):
            if len(cur) == len(nums):
                res.append(cur.copy())
                return
            if i >= len(nums): return
            for j in range(len(check)):
                if not check[j]:
                    check[j] = True
                    cur.append(nums[j])
                    dfs(i+1,cur)
                    check[j] = False
                    cur.pop()
                    dfs(i+1,cur)
        dfs(0,[])
        return res