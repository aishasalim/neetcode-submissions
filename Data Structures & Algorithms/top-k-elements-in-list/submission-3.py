class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # run a loop through each item in the list
        length_dict = {}
        for num in nums:
            if num in length_dict:
                length_dict[num] +=1 
            else:
                length_dict[num] =1 
        # nums = [3, 0, 1, 0]
        # length_dict = {3: 1, 0: 2, 1: 1}
        out = []
        for i in range(0, k):
            max_key = 0
            frequency = 0
            for key in length_dict:
                if length_dict[key] > frequency and key not in out:
                    max_key = key
                    frequency = length_dict[key]
            out.append(max_key)
        return out
