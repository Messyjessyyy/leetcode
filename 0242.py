class Solution: 
    def isAnagram(self, s: str, t: str) -> bool: 

        if len(s) != len(t): // If lengths differ, they cannot be anagrams
            return False
        
        count_s = {} // Dictionary to count characters in s
        count_t = {} // Dictionary to count characters in t
        
        for char in s: // Count characters in s
            count_s[char] = count_s.get(char, 0) + 1 // Increment count for char in s
        
        for char in t: // Count characters in t
            count_t[char] = count_t.get(char, 0) + 1 // Increment count for char in t
        
        return count_s == count_t // Compare character counts for both strings
