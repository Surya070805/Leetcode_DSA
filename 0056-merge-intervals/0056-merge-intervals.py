class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        e=0
        res=[intervals[0]]
        for i in range(1,len(intervals)):
            if res[e][1]>=intervals[i][0]:
                res[e][1]=max(res[e][1],intervals[i][1])
            else:
                e+=1
                res.append(intervals[i])
        return res
            


        


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna