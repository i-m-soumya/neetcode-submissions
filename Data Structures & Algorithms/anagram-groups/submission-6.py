class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictinary = {}
        result = []
        for str in strs:
            sortedStr = ''.join(sorted(str))
            if(dictinary.get(sortedStr, 0) == 0):
                dictinary[sortedStr] = [str]
            else:
                dictinary[sortedStr].append(str)
        for value in dictinary.values():
            result.append(value)
        return result