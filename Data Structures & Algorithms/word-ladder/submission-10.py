class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList.append(beginWord)
        map = defaultdict(list)
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j+1:]
                map[pattern].append(word)

        q = deque()
        q.append(beginWord)
        visit = set()
        visit.add(beginWord)
        step = 0
        while q:
            step += 1
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord: return step
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j+1:]
                    for nei in map[pattern]:
                        if nei not in visit:
                            q.append(nei)
                            visit.add(nei)
        return 0