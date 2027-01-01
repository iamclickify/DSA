class Solution:
    def validPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1

        def helper_function(i,j,s):
            while i < j:
                if s[i] == s[j]:
                    i = i + 1
                    j = j - 1

                else:
                    return False

            return True

        while i < j:
            if s[i] == s[j]:
                i = i + 1
                j = j - 1
                continue
            
            else:
                return helper_function(i+1, j , s) or helper_function(i, j-1, s)

        return True
                    
        
        