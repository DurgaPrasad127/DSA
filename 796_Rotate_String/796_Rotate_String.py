class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
            
        l1 = list(s)
        l2 = list(goal)
        
        for _ in range(len(l1)):
            if l1 == l2:
                return True
            l1.append(l1.pop(0))
            
        return False