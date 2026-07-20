class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # using 2 pointers would mean O(n^2) loops because I would have to iterate over
        # a subarray of nums that came before the pointer

        # instead, I could find the complements, check if the exist before?
        # build a new array (hashmap?) as we go, add the complement of each number
        # track where we are with i, if that complement exists, return the index
        # must be a hashmap, we need the index
        # the value is the key


        here = 0
        comp = {}

        for i in range(len(numbers)):
            temp = target - numbers[i]
            print(numbers[i])

            if numbers[i] in comp:
                return [comp[numbers[i]], i + 1]
            
            comp[temp] = i + 1

        return [0,0]

        