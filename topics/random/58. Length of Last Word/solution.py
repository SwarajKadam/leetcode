class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        sum = 0

        for i in range(len(s)-1, -1,-1):
            if s[i] == ' ' and sum!=0:
                break
            elif s[i]!= ' ':
                sum+=1
            
        return sum
        