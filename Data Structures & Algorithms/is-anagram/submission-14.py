class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen={}

        for i in s:
            seen[i] = seen.get(i,0)+1
        val_set = set(seen.values())
        same = Counter(t) == seen
        return same