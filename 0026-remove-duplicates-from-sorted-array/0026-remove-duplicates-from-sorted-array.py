class Solution(object):
    def removeDuplicates(self, nums):
        i,j=0,0
        if len(nums) in (0,1):
            return len(nums)
        while j<len(nums):
            if nums[i]!=nums[j]:
                i=i+1
                nums[i]=nums[j]
                j+=1
            else:
                j=j+1
        return i+1



        """
        :type nums: List[int]
        :rtype: int
        """
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna