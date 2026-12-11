class MedianFinder:

    def __init__(self):
        self.lst = []
        

    def addNum(self, num: int) -> None:
        self.lst.append(num)
        self.lst = sorted(self.lst)
        

    def findMedian(self) -> float:
        if len(self.lst) % 2 != 0:
            return self.lst[len(self.lst) // 2] * 1.0
        else:
            return 0.5 * self.lst[len(self.lst) // 2] + 0.5 * self.lst[len(self.lst) // 2 - 1]
        