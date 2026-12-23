from collections import defaultdict  
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagramdic = defaultdict(list)

        for s in strs:
            counter = [0] * 26
            for c in s:
                counter[ord(c) - ord('a')] += 1
            key = tuple(counter)
            anagramdic[key].append(s)

        return list(anagramdic.values())

    

        