class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_new = "".join(char for char in s if char.isalnum())

        right = 0
        left = len(s_new) - 1
        print(s_new)
        for i in range(len(s_new)):
            if s_new[right].lower() != s_new[left].lower():
                return False
            right+=1
            left-=1
        return True

        
        