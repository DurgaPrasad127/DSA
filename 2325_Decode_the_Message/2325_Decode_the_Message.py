class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        alpha = "abcdefghijklmnopqrstuvwxyz"
        key = "".join(dict.fromkeys(key.replace(" ", "")))
        d = {' ':' '}
        for k in range(len(key)):
            if key[k] not in d:
                d[key[k]] = alpha[k]
            else:
                continue
        res = ""
        for ch in message:
            res += d[ch]
        return res

        """key = "".join(dict.fromkeys(key.replace(" ", ""))) or : (below)
        s = "the quick brown fox jumps over the lazy dog"
        seen = set()
        res = []
        for ch in s:
            if ch != " " and ch not in seen:
                seen.add(ch)
                res.append(ch)
        result = "".join(res)
        print(result)
        # thequickbrownfxjmpsvlazydg"""