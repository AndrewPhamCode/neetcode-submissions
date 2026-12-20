class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return - 1
        
        def canMake(day):
            bouquets = 0 
            streak = 0  
            for bloom in bloomDay:
                if bloom <= day:
                    streak += 1
                    if streak == k:
                        bouquets += 1
                        streak = 0
                else:
                    streak = 0 
            return bouquets >= m

        l, r = min(bloomDay), max(bloomDay)
        while l < r:
            mid = (l + r) // 2
            if canMake(mid):
                r = mid
            else:
                l = mid + 1
        return l


        
                
