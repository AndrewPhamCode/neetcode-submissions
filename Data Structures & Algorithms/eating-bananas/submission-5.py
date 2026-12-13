class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r 

        #the minimum amount of hours required is the len of piles
        while l <= r:
            k = (l + r) // 2
            #we iterate through every value in the k range, use binary 
            #the max k is the largest value of pile
            totalTime = 0 
            for p in piles:
                totalTime += math.ceil(float(p) / k)
                #we check the smaller k rates since we are under h 
            if totalTime <= h:
                res = k 
                r = k - 1 
            else:
                l = k + 1 
        return res



