class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        alldict=[]
        for word in strs:
            tempdict={}
            for i in range(len(word)):
                if word[i] not in tempdict:
                    tempdict[word[i]]=1
                else:
                    tempdict[word[i]]+=1
            alldict.append([word,tempdict])
        newdict={}
        for word,tempdict in alldict:
            key=tuple(sorted(tempdict.items()))
            if key not in newdict:
                newdict[key]=[word]
            else:
                newdict[key].append(word)
        return list(newdict.values())

        
        
