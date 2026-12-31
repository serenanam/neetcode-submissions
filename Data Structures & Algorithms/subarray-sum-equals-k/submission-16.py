class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pre = {0: 1}
        currSum = 0
        cnt = 0
        for i in range(len(nums)):
            currSum += nums[i]
            cnt += pre.get(currSum - k, 0)
            pre[currSum] = pre.get(currSum, 0) + 1
        
        return cnt


