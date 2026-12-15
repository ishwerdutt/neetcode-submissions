class Solution:
    def scoreOfString(self, s: str) -> int:
        i = 0
        cum_sum = 0
        n = len(s)
        while i < n and i+1 < n:
            cum_sum+=abs(ord(s[i]) - ord(s[i+1]))
            i+=1

        return cum_sum

        