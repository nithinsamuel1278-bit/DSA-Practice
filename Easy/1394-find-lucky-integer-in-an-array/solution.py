class Solution(object):
    def findLucky(self, arr):
        d={}
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        l=[-1]
        for j in d.keys():
            if j==d[j]:
                l.append(j)
                
        print(l)
        return max(l)
        """
        :type arr: List[int]
        :rtype: int
        """
        
