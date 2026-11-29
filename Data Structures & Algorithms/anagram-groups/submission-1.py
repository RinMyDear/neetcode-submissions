class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def tuplize(n):
            initial=[0]*26
            for word in n:
                index=ord(word)-ord('a')
                initial[index]+=1
            return initial
        dict1={}
        for w in strs:
            t1=tuple(tuplize(w))
            if t1 not in dict1:
                dict1[t1]=[w]
            else:
                dict1[t1].append(w)
        return list(dict1.values())