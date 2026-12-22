class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        freq = {}
        pairs = 0
        for x in nums:
            count = freq.get(x, 0)
            pairs += count
            freq[x] = count + 1
        return pairs