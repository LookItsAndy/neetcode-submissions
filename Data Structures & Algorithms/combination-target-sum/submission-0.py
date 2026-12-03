class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        result = []



        def backtrack (i, cur, total):

            # base case
            if total == target:
                result.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return

            cur.append(nums[i])
            # choice 1 
            backtrack(i, cur, total + nums[i])
            cur.pop()
            # choice 2
            backtrack(i+1, cur, total)



        backtrack(0, [], 0)
        return result