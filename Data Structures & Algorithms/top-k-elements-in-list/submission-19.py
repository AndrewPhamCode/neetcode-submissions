class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]
        #current count
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        #key, value pair creating the buckets 
        #nums = [1,2,2,3,3,3] {1: 1, 2: 2, 3: 3} 
        #freq = [[],[1],[2],[3]]
        for num, cnt in count.items():
            freq[cnt].append(num)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                #append until we hit k values in res
                res.append(num)
                if len(res) == k:
                    return res
