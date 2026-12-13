class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        return self.prefixSumSolution(nums)
    
    def prefixSumSolution(self, nums):
        prefixSumHash = {0:-1}
        currentSum = 0
        maxLen = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                currentSum -= 1
            else:
                currentSum += 1
            
            if currentSum in prefixSumHash:
                maxLen = max(i - prefixSumHash[currentSum], maxLen)
            
            if currentSum not in prefixSumHash:
                prefixSumHash[currentSum] = i
        print(maxLen)
        return maxLen

