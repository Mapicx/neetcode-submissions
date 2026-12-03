class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        weaker = {v for _, v in edges}
        stronger = [i for i in range(n) if i not in weaker]
        return stronger[0] if len(stronger) == 1 else -1
