class Solution(object):
    def maximumWealth(self, accounts):
        total=0
        for i in accounts:
            if sum(i)>total:
                total=sum(i)
        return total