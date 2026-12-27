class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        p = x
        while p < 100 and t > 0:
            if p < 70:
                if t >= fastRate:
                    t -= fastRate
                    p += 1
                else:
                    break
            else:
                if t >= slowRate:
                    t -= slowRate
                    p += 1
                else:
                    break
        #print(p)
        return p
        