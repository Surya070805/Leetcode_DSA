class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        uniqset=set()
        left=0
        p=len(nums)
        cursum,maxsum=0,0
        for i in range(p):
            while nums[i] in uniqset or len(uniqset)==k:
                uniqset.remove(nums[left])
                cursum-=nums[left]
                left=left+1

            cursum+=nums[i]
            uniqset.add(nums[i])
            if len(uniqset)==k:
                maxsum=max(cursum,maxsum)
        return maxsum



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna