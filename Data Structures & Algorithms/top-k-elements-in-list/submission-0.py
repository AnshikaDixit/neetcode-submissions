class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count = {}
        # # 1. Correctly populate the frequency dictionary
        # for num in nums:
        #     count[num] = count.get(num, 0) + 1
        
        # # 2. Sort the unique numbers based on their frequency (highest first)
        # sorted_elements = sorted(count, key=count.get, reverse=True)
        
        # # 3. Return the top k elements using slicing
        # return sorted_elements[:k]

        # 1. Empty dictionary for Frequency count 
        count = {}
        
        # 2. Buckets array (List of lists). Size = len(nums) + 1
        buckets = [[] for _ in range(len(nums) + 1)]
        
        # Step 1: Create Frequency Map
        for num in nums:
            count[num] = count.get(num, 0) + 1
            
        # Step 2: Add Elements on their frequency index
        for num, freq in count.items():
            buckets[freq].append(num)
            
        # Step 3: Traverse from last (highest frequency) to get the ans
        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res