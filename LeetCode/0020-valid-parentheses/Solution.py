class Solution:
    def isValid(self, s: str) -> bool:
        brackets={
            "{":"}",
            "[":"]",
            "(":")"
        }
        stack=[]
        for i in s:
            if i in brackets:
                stack.append(i)
            else:
                    if stack and brackets[stack[-1]]==i:
                     stack.pop()
                    else:
                        return False
        
            
        return True if not stack else False

             
        
    
        

