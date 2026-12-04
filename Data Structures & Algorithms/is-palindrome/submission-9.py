class Solution:
    def isPalindrome(self, s: str) -> bool:
       
        c = "".join(char for char in s if char.isalnum())
        c=c.lower()
        left=0
        right=len(c)-1
        answer=True
        while left<right:
            if c[left]==c[right]:
                left=left+1
                right=right-1
            else:
                return False
        return True    