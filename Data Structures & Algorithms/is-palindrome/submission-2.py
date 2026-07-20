import math

class Solution:
    def isPalindrome(self, s: str) -> bool:

        if len(s) == 0 or len(s) == 1:
            return True

        left = 0
        right = len(s) - 1
        half = math.floor(len(s)/2)
        s = str.lower(s)
        print(s)
        
        while (left < right):
            left_an = s[left].isalnum()
            right_an = s[right].isalnum()

            if not left_an:
                left += 1
            elif not right_an:
                right -= 1
            else:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            
        
        return True