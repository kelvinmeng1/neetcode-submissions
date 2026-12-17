class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)

       #def count_letters(a):
         #   seen = {} 
          #  for letter in a.replace(" ", "").lower():
           #     if letter not in seen:
            #        seen[letter] = 1
             #   else:
              #      seen[letter] += 1
           # return seen
        
       # return count_letters(s) == count_letters(t)"""
                
