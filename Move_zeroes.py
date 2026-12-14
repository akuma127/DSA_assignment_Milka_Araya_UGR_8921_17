
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        x=0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[x]=nums[i]
                if i!=x:
                    nums[i]=0
                x +=1
            
            
print(str([1,2,3,4]))
