class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        x=[0]
        for i in range (len(gain)):
            x.append(gain[i]+x[i])
        return max(x)



def compress(chars):
        s= ""
        count=1
        i=0
        while i<len(chars):
            if chars[i]!=chars[i+1]:
                s+ chars[i]
            for j in range(i+1,len(chars)):
                if chars[j]==chars[i]:
                    count+=1
            s+ chars[i]
            i+=count
            count=0
        return list(s)
print( compress([1,2,1,1,2,2,3,3,3,3,3,4,5]))