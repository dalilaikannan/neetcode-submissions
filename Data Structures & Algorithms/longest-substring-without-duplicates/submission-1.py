class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # first thoughts: start at each char, add to a hashmap
        # for each char, check if that key alr exists, if it does
        # check with the lingest seq counter, if bigger replace
        # else empty the hashmap, go to next letter
        # this will be o(n^2)?

        # instead we go for a sliding window, solves it in an O(n) time

        letters = {}
        max_window = 0
        left = 0

        for i in range(len(s)):
            # check if the current letter is in the hashmap, if not add it
            # extend window by one, do the same check on the newly added letter
            # if in hashmap, window moves over and shrinks by how many it moves over
            # we check max_window with the current and update if necessary
            if s[i] not in letters:
                letters[s[i]] = i
            else:
                if letters[s[i]] >= left:
                    left = letters[s[i]] + 1
                letters[s[i]] = i

            max_window = max(max_window, i - left + 1)
                
        return max_window
            