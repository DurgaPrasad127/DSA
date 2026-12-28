class Solution:
    def pivotInteger(self, n: int) -> int:
        if n == 1:
            return 1
        res = [i for i in range(1,n+1)]
        #print(res)

        for i in range(1,len(res)):
            #print(res[:i+1],"\n",res[i:])
            if sum(res[:i+1]) == sum(res[i:]):
                return res[i]
        return -1

"""sol = Solution()

test_cases = [
    (1, 1),       # smallest possible n (edge case)
    (2, -1),      # small n, no pivot
    (4, -1),      # LeetCode example 3
    (8, 6),       # LeetCode example 1 (6^2 = 36)
    (49, 35),     # valid pivot (35^2 = 1225)
    (288, 204),   # largest valid pivot under 1000 (204^2 = 41616)
    (999, -1),    # near upper limit, no pivot
    (1000, -1),   # max constraint, no pivot
]

for n, expected in test_cases:
    actual = sol.pivotInteger(n)
    status = "PASS" if actual == expected else "FAIL"
    print(f"n={n:<4} -> got {actual:<4} (expected {expected:<4}) [{status}]")"""