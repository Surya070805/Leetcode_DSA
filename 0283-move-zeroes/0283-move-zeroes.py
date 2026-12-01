class Solution(object):
    def moveZeroes(self, nums):
        zero, itg = 0, 0
        k = len(nums)

        while itg < k:
            if nums[zero] != 0:
                zero += 1
                if zero > itg:
                    itg = zero

            elif nums[itg] == 0:
                itg += 1

            else:
                nums[zero], nums[itg] = nums[itg], nums[zero]
                zero += 1
                itg += 1

        return nums

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna