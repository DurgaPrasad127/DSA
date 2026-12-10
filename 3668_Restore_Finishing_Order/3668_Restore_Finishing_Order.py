class Solution:
    def recoverOrder(self, order, friends):
        res = []
        for num in order:
            if num in friends:
                res.append(num)
        return res