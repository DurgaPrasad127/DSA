class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if (
            "HHH" in hamsters
            or hamsters == "H"
            or (len(hamsters) > 1 and (hamsters[0] == hamsters[1] == "H" or hamsters[-1] == hamsters[-2] == "H"))
        ):
            return -1

        fb = 0
        i = 0
        while i < len(hamsters):
            if hamsters[i] == "H":
                fb += 1
                if i + 1 < len(hamsters) and hamsters[i + 1] == ".":
                    i += 3
                else:
                    i += 1
            else:
                i += 1
        return fb