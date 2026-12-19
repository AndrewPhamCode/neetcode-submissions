class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        
        while l <= r:
            m = (l + r) // 2
            currentLoad = 0 
            totalDays = 1

            for weight in weights:
                if currentLoad + weight > m:
                    totalDays += 1
                    currentLoad = weight 
                else:
                    currentLoad += weight 
            if totalDays > days:
                l = m + 1 
            else:
                r = m - 1
        return l


