class Solution:
    def isPalindrome(self, s: str) -> bool:
         c= "".join(char for char in s if char.isalnum()).lower()

         return c==c[::-1]
        
