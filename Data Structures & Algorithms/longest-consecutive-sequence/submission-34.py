class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0 
        #check if the value before is in set, if not its the start of seq 
        for num in numSet:
            if (num - 1) not in numSet:
                length = 1 
                while (num + length) in numSet:
                    length += 1 
                longest = max(longest, length)
        return longest