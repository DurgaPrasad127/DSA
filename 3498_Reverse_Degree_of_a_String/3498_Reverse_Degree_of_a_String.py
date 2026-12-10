class Solution:
    def reverseDegree(self, s: str) -> int:
        rev = ['z','y','x','w','v','u','t','s','r','q','p','o','n','m','l','k','j','i','h','g','f','e','d','c','b','a']
        res = 0
        for i in range(len(s)):
            idx = rev.index(s[i]) + 1
            res += idx * (i + 1)
        return res