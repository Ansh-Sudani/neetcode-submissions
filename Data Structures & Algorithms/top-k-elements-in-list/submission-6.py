class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}
        hlist = []
        for num in nums:
            if num in hmap:
                hmap[num]+=1
            else:
                hmap[num]=1
        srted = sorted(hmap.items(), key = lambda x:x[1],reverse = True)
        for key,val in srted[:k:]:
            hlist.append(key)
        return hlist   