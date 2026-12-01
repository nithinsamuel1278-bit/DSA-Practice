class Solution(object):
    def addToArrayForm(self, num, k):
        num1=""
        for i in num:
            num1+=str(i)
        l=str(int(num1)+k)
        l1=[]
        for i in l:
            l1.append(int(i))
        return l1
        """
        :type num: List[int]
        :type k: int
        :rtype: List[int]
        """
        
