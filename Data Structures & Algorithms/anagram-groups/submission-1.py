class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # anagram_map = defaultdict(list)
        
        # # Loop for every word
        # for s in strs:
        #     # Sort each word
        #     # Eg: "cat" -> sorted -> "act"
        #     sorted_key = "".join(sorted(s))
            
        #     # Add original word in that key 
        #     anagram_map[sorted_key].append(s)
            
        # # Return all the sublists 
        # return list(anagram_map.values())
        anagram_map = defaultdict(list)
        
        for s in strs:
            # Use an array of size O(26)
            count = [0] * 26  
            
            for char in s:
                # ord(char) - ord('a') - find ASCII Values
                count[ord(char) - ord('a')] += 1
                
            # convert list to tuple to make it disctionary's key
            count_key = tuple(count)
            
            # Append original string in map
            anagram_map[count_key].append(s)
            
        return list(anagram_map.values())
        