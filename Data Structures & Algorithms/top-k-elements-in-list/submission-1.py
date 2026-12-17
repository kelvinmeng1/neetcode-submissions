class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
# make a dict w/ keys as numbers and values as the frequency
# then take the largest, second largest, and so on for each value of k 

        seen = {}
        for i in nums:
            if i not in seen:
                seen[i] = 1 
            else:
                seen[i] += 1 
    
        final = []
        for i in range(k): 
            # get the entry w/ the highest value, and then delete it from the dict
            best = max(seen, key=seen.get)
            final.append(best)
            del seen[best]
    
        return final