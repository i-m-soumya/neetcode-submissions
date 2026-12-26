# dictinary space is O(26) = O(1) because -> s and t consist of lowercase English letters. 

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictinary = {}
        for char in s:
            count = dictinary.get(char, 0)
            dictinary[char] = count + 1
        for char in t:
            count = dictinary.get(char, 0)
            dictinary[char] = count - 1
        if any(value != 0 for value in dictinary.values()):
            return False
        return True
        