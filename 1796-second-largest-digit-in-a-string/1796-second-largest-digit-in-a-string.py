class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second_largest = -1

        for c in s:
            if c.isdigit():
                digit = int(c)
                if digit > largest:
                    second_largest = largest
                    largest = digit
                    
                if digit < largest and digit > second_largest:
                    second_largest = digit
            
            else:
                continue
        return second_largest
        
            