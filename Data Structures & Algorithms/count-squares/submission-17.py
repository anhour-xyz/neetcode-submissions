class CountSquares:

    def __init__(self):
        self.cnt = defaultdict(int)
        self.points = []

    def add(self, point: List[int]) -> None:
        self.cnt[tuple(point)] += 1
        self.points.append(point)

    def count(self, point: List[int]) -> int:
        res = 0
        x2, y2 = point
        for x1, y1 in self.points:
            if x1 == x2 or y1 == y2 or abs(x1-y1) != abs(x2-y2):
                continue
            res += self.cnt[(x1,y2)] * self.cnt[(x2,y1)]
        return res