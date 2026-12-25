class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        i = 0
        j = 0
        count = {}
        maxC = 0

        while j < len(s):
            if not count.get(s[j]):
                count[s[j]] = 0
            count[s[j]] += 1

            windowSize = j - i + 1
            maxEle = 0
            if count.values():
                maxEle = max(list(count.values()))

            diff = windowSize - maxEle
            if diff <= k:
                maxC = max(maxC, windowSize)
            else:
                count[s[i]] -= 1
                i += 1
            j += 1
        
        return maxC
        