class Solution:
    def isPalindrome(self, s: str) -> bool:
        # # 1. Keep only alphanumeric characters and convert to lowercase
        # cleaned = "".join(char.lower() for char in s if char.isalnum())
        
        # # 2. Check if the cleaned string reads the same backwards
        # return cleaned == cleaned[::-1]
        left, right = 0, len(s) - 1
        
        while left < right:
            # Skip non-alphanumeric characters from the left
            while left < right and not s[left].isalnum():
                left += 1
            # Skip non-alphanumeric characters from the right
            while left < right and not s[right].isalnum():
                right -= 1
                
            # Compare the characters (case-insensitive)
            if s[left].lower() != s[right].lower():
                return False
                
            # Move both pointers inward
            left += 1
            right -= 1
            
        return True