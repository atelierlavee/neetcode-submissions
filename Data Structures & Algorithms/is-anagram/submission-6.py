class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        track = {}
        for ch in s:
            track[ch] = track.get(ch, 0) + 1

      
        for ch in t:
            if ch not in track:
                return False
            track[ch] -= 1

            if track[ch] == 0:
                del track[ch]

        return not track