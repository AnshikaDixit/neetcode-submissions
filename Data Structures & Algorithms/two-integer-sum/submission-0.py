class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # arr = []
        # for index in range(len(nums)):
        #     for j in range(index + 1, len(nums)):
        #         if nums[index]+nums[j]==target:
        #             arr.append(index)
        #             arr.append(j)
        #             return arr
        seen = {}

        for index, num in enumerate(nums):
            # search the number required to return the target 
            complement = target - num

            # if we have already found the complement number
            if complement in seen:
                # then return that no's index and current index
                return [seen[complement], index]

            # if not, add current number and its index in the dictionary me
            seen[num] = index