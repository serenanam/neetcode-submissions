class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnts = {}
        for n in nums:
            cnts[n] = cnts.get(n, 0) + 1

        freq = [[] for i in range(len(nums)+1)]
        for n in cnts:
            freq[cnts[n]].append(n)
        
        res = []
        for i in range(len(freq) -1, -1, -1):
            for j in range(len(freq[i])):
                if k == 0:
                    return res
                res.append(freq[i][j])
                k -= 1
        return res