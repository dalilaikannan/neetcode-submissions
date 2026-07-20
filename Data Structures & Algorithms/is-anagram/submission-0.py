class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_map = {}
        word_len = len(s)

        # edge case up first, check length
        if len(s) != len(t):
            return False

        # if new letter, put in hashmap, else new one
        for i in range(word_len):
            char = s[i]
            if char in letter_map:
                letter_map[char] += 1
            else:
                letter_map[char] = 1

        # walk through hashmap, decrement with t and check if all are 0

        for i in range(word_len):
            char = t[i]
            if char in letter_map:
                letter_map[char] -= 1
            else:
                letter_map[char] = 1

        return all(v == 0 for v in letter_map.values())