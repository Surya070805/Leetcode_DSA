class Solution(object):
    def twoSum(self, numbers, target):
        i,j=0,len(numbers)-1
        sums=0
        while i<=j:
            sums=numbers[i]+numbers[j]
            if sums==target:
                return [i+1,j+1]
            elif sums>target:
                j=j-1
            else:
                i=i+1
        return none

        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna