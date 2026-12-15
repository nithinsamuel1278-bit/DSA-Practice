class Solution(object):
    def reverseByType(self, s):
        ch=""
        l=[]
        l1=[]
        for i in s:
            if i.isalpha():
                l.append(i)
            else:
                l1.append(i)
        l.reverse()
        l1.reverse()
        n=c=0
        for i in s:
            if i.isalpha():
                ch+=l[n]
                n+=1
            else:
                ch+=l1[c]
                c+=1
        return ch


        """
        :type s: str
        :rtype: str
        """
        
