class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check_palindrone(left, right) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        left = 0
        right = len(s) - 1
        while left < right:
            if s[left] != s[right]:
                skip_left = check_palindrone( left +1, right)
                skip_right =  check_palindrone(left, right - 1,)
                return skip_left or skip_right
            left += 1
            right -= 1

        return True
        