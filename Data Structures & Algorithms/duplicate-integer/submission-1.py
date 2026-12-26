# Brute force approach is for each element check the whole array
# To solve it in O(n) -> save each element in each pass and before
# saving check if it exists in set, if yes then return true 
# before finding any match if the input array is complete then we
# can return false.
# For speed we are trading memory

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        visited = set()
        for num in nums:
            if num in visited:
                return True
            else:
                visited.add(num)
        return False    