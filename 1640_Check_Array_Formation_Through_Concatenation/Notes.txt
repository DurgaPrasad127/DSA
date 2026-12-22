class Solution:
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:
        d = {p[0]:i for i,p in enumerate(pieces)}
        #print(d)
        tmp = []
        for a in arr:
            if a in d:
                tmp.extend(pieces[d[a]])
        #print(tmp)
        return tmp == arr