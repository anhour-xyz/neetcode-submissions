class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        pre = [1]
        row = 0
        while row != rowIndex:
            row += 1
            temp = []
            for i in range(row+1):
                if i == 0 or i == row: temp.append(1)
                else: temp.append(pre[i-1]+pre[i])
            pre = temp
        return pre