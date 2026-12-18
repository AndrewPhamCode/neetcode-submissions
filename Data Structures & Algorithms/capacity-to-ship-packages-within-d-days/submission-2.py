class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)

        while l <= r:
            m = (l + r) // 2
            totalDays = 1
            capacity = 0

            for weight in weights:
                
                if weight + capacity > m:
                    totalDays += 1 
                    capacity = weight
                else:
                    capacity += weight
            if totalDays > days:
                l = m + 1 
            else:
                r = m - 1
        return l
                    

