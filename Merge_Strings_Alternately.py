class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        index1= 0
        index2= 0
        string=""
        for i in range(min(len(word1),len(word2))):
            string += word1[index1] + word2[index2]
            index1 +=1
            index2 +=1
        if len(word1) == len(word2):
            return string
        elif len(word1)>len(word2):
            string += word1[len(word2):]
            return string
        elif len(word1)<len(word2):
            string += word2[len(word1):]
            return string