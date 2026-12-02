class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        hashtable = {}
        max_len = 0
        debut = 0
        
        for i in range (len(s)):
            
            if s[i] not in hashtable:
                hashtable[s[i]] = i
            
            else:
                if hashtable[s[i]] >= debut:
                    debut = hashtable[s[i]] + 1

                hashtable[s[i]] = i
            
            max_len = max(i - debut + 1, max_len)
        
        return max_len
        