class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()  # This is our hash set
        
        for num in nums:
            # If the number is already in our set, we found a duplicate!
            if num in seen:
                return True
            # Otherwise, add it to the set and keep moving
            seen.add(num)
            
        # If we loop through the whole list and find nothing, there are no duplicates
        return False