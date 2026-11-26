class Solution(object):
    def mergeAlternately(self, word1, word2):
        n= min(len(word1),len(word2))
        output=""
        for i in range(n):
            output+=(word1[i])
            output+=(word2[i])
        if len(word1)>n:
            output+=(word1[n:])
        else:
            output+=(word2[n:])
            
        return output

        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna