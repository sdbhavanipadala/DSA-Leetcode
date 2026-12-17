class Solution(object):
    def runningSum(self, nums):
        l=[]
        total=0
        for i in nums:
            total=total+i
            l.append(total)
        return l

