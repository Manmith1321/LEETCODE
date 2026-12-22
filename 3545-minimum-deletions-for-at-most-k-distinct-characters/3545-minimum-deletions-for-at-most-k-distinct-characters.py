
from collections import Counter

class Solution:
    def minDeletion(self, s, k):
        freq = Counter(s)
        frequencies = sorted(freq.values())

        deletions = 0
        distinct = len(frequencies)

        while distinct > k:
            deletions += frequencies[0]
            frequencies.pop(0)
            distinct -= 1

        return deletions
