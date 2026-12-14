class Solution(object):
    def findWords(self, words):
        c=c1=c2=c3=0
        l=[]
        for i in words:
            c=c1=c2=c3=0
            for j in i:
                if j.lower() in  "qwertyuiop":
                    c1+=1
                elif j.lower() in "asdfghjkl":
                    c2+=1
                elif j.lower() in "zxcvbnm":
                    c3+=1
                else:
                    pass
            if c1==len(i):
                l.append(i)
            elif c2==len(i):
                l.append(i)
            elif c3==len(i):
                l.append(i)
            else:
                pass
        return l

        """
        :type words: List[str]
        :rtype: List[str]
        """
        
