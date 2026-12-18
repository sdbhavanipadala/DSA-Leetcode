class Solution(object):
    def mostWordsFound(self, sentences):
        max=0
        for i in sentences:
            if len(i.split())>max:
                max=len(i.split())
        return max