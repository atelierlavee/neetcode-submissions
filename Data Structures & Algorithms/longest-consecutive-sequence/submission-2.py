class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        track = set(nums)
        result = 0
        for elem in track:
            if elem - 1 not in track:
                length = 1
                while elem + length in track:
                    length += 1
                result = max(result, length)
        return result