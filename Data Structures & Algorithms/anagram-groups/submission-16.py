
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}

        for word in strs:
            posTracker = [0] * 26

            for ch in word:
                posTracker[ord(ch) - 97] += 1

            key = tuple(posTracker)

            if key in group:
                group[key].append(word)
            else:
                group[key] = [word]

        return list(group.values())