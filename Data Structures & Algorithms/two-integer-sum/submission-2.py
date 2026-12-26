class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = {}
        count = 0
        for num in nums:
            compliment = target - num
            if compliment in visited:
                return [visited[compliment], count]
            else:
                visited[num] = count
            count += 1
