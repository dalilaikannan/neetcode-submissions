from collections import Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # edge case: just 1 string or no string
        result = []

        if len(strs) == 1:
            result.append([strs[0]])
            return result
        elif len(strs) == 0:
            return result

        # remember to remove the ones we alread found anagrams for
        while len(strs) != 0:
            temp = strs[0]
            strs.remove(strs[0])
            anagrams = self.getAnagrams(strs, temp)
            result.append(anagrams)

            ## wont work, needs to remove the anagrams too
        return result

    # takes in a word, checks the list for anagrams, sends back a list of anagrams
    # if none, empty list, append it to result
    def getAnagrams(self, words: List[str], word: str) -> List[str]:
        ans = [word]

        for w in words[:]:
            if Counter(w) == Counter(word):
                ans.append(w)
                words.remove(w)
                
        return ans
