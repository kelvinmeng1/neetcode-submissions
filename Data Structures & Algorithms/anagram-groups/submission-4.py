class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for word in strs: 
            count = [0] * 26 # make a list with 26 0s            
            for letter in word: 
                count[ord(letter) - ord("a")] += 1 # adding 1 to its assoc. char
            seen[tuple(count)].append(word) # tuple so it can be the key
        return list(seen.values())
            
