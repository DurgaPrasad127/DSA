class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split(" ")
        res = []

        for t in tokens:
            word, key = t.split("#")
            shift = int(key) % 26

            dcrp = []
            for ch in word:
                pos = ord(ch) - ord("a")
                new_pos = (pos - shift) % 26
                dcrp.append(chr(new_pos + ord("a")))

            res.append("".join(dcrp))
            
        return " ".join(res)