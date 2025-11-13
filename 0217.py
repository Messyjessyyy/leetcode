class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:

       hash_set = set() // Create an empty set to store unique numbers
         for num in nums: // Iterate through each number in the input list
              if num in hash_set: // Check if the number is already in the set
                return True // If it is, we found a duplicate, return True
              hash_set.add(num) // Add the number to the set
            return False // If no duplicates were found, return False 
            
        