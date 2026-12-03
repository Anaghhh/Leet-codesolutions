class Solution:
    def isPalindrome(self, x: int) -> bool:
        n=x
        digit=0
        while(n>0):
            rev=n%10
            digit=digit*10+rev
            n=n//10
        if digit==x:
            return True
        else:
            return False

        