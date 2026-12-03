class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        hashtable = {}
        len_s = len(s)
        debut = 0

        for i in range (len_s):

            if s[i] in hashtable:
                hashtable[s[i]] += 1
            
            else:
                hashtable[s[i]] = 1

            if (i - debut + 1) - max(hashtable.values()) > k:
                hashtable[s[debut]] -= 1
                debut += 1

        return i - debut + 1
        