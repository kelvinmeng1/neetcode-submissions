class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        ints = set(nums) 
        best = 0; current = 0; streak = 0

# if i - 1 doesn't exist for a number, see how long the chain is of consecutive i + 1s is
# then compare that chain with every number for which i - 1 doesn't exist 

        for i in ints:
            if i - 1 not in ints: # if you are the start of the chain, add one to the streak 
                streak = 1 
                current = i
                while current + 1 in ints:
                    streak += 1 
                    current += 1
                if streak > best: 
                    best = streak 
        
        return best
