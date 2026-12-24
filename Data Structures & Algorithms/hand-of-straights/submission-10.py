class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0: return False
        map = defaultdict(int)
        start = float('inf')
        for h in hand:
            map[h] += 1
            start = min(start,h)

        for i in range(n // groupSize):
            if start not in map: return False
            map[start] -= 1
            if map[start] == 0: del map[start]
            cur = start
            for j in range(groupSize-1):
                cur += 1
                if cur not in map:
                    return False
                map[cur] -= 1
                if map[cur] == 0: del map[cur]
            start += 1
        return True


        
