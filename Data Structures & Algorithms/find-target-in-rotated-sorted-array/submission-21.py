class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #set up binary search 
        l, r = 0, len(nums) - 1 

        while l <= r:
            m = l + (r - l) // 2
            if nums[m] == target:
                return m 

            #check to see if left pointer is smaller than mid
            elif nums[l] <= nums[m]:
                if nums[l] <= target <= nums[m]:
                    r = m - 1 
                else:
                    l = m + 1 
            else:
                if nums[m] <= target <= nums[r]:
                    #target = 3
                    #4, 5, 6, 1 , 2, 3
                    l = m + 1 
                else:
                    r = m - 1 
        return -1
