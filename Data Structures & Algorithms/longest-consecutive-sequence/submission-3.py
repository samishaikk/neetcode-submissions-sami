class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
            
        nums.sort()
        longest = 1
        current = 1
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]:
                continue
            elif nums[i] == nums[i-1]+1:
                current +=1
            else:
                current = 1

            longest = max(longest,current)

        return longest


        # if not nums:
        #     return 0
    
        # num_set = set(nums)
        # longest = 0
    
        # for num in num_set:
        #     if num-1 not in num_set:
        #         current_num = num
        #         current_length = 1
            
        #         while current_num+1 in num_set:
        #             current_num+=1
        #             current_length+=1
                
        #         longest = max(longest,current_length)
        
        # return longest



