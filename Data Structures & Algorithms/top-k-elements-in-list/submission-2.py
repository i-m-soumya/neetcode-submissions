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
        #sortedFre = sorted(frequency.items(), key = lambda x:x[1], reverse = True)
        #top_k = sortedFre[:k]
        #for value in top_k:
        #    result.append(value[0])
        #return result
        freq_list = [[] for _ in range(len(nums) + 1)]
        for item in frequency:
            freq_list[frequency[item]].append(item)
        for i in range(len(freq_list) - 1, -1, -1):
            if(len(freq_list[i]) != 0 ):
                for j in freq_list[i]:
                    result.append(j)
                    if (len(result) == k):
                        return result

        
        
        