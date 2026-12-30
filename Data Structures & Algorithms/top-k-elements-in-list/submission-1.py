class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        result = []
        for num in nums:
            value = frequency.get(num, 0)
            if(value == 0):
                frequency[num] = 1
            else:
                frequency[num] = value + 1
        sortedFre = sorted(frequency.items(), key = lambda x:x[1], reverse = True)
        top_k = sortedFre[:k]
        for value in top_k:
            result.append(value[0])
        return result
        