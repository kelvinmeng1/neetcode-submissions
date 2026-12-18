class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # make a dict with all the counts
        # multiply every entry and count in the dictionary besides its own 
        # O(2n)
        
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        final = []

        for num in nums:
            total = 1
            for number, freq in count.items():
                if num == number: 
                    total *= number ** (freq - 1)
                else:
                    total *= number ** freq
            final.append(total)
          

        return final   
            
            
        
            # multiply every entry and count, and delete the current count by one for whatever the number is 
            # 


            