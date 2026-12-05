class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        if numChildren <= 7:
            return 0
            
        mins = 0
        while numChildren >= 0:
            if numAdults >= 4 and numChildren >= 8:
                numAdults -= 4
                numChildren -= 8
                mins += 5
            elif numAdults < 4:
                candies = 12 - numAdults
                if candies >= numChildren + 1:
                    return mins
                    
                numChildren -= candies
                numAdults = 0
                mins += 5
            else:
                return mins
                
        return mins
                