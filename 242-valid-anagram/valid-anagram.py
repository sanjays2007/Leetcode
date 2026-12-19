class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # return sorted(s) == sorted(t)
        if len(s) != len(t):
            return False
        
        else:
            res = True

            for ch in s:
                if s.count(ch) != t.count(ch):
                    return False
            
            return True

        
        
