class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map_StoT = {}
        map_TtoS = {}
        for i in range(len(s)):
            char_s = s[i]
            char_t = t[i]
            if char_s in map_StoT:
                if map_StoT[char_s] != char_t:
                    return False
            else:
                map_StoT[char_s] = char_t
            if char_t in map_TtoS:
                if map_TtoS[char_t] != char_s:
                    return False
            else:
                map_TtoS[char_t] = char_s
        return True