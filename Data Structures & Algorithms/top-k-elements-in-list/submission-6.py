class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in nums:
            if i not in count:
                count[i] = 1 
            else:
                count[i] += 1 
        
        freq = []
        for i in range(len(nums) + 1):
            freq.append([])

        for num, frequency in count.items(): 
        # gives back both the key and the value
            freq[frequency].append(num)

        final = []

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                final.append(num)
            if len(final) == k:
                return final