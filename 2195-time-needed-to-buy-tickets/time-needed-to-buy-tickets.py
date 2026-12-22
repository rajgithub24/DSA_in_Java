class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        time = 0
        for i in range(len(tickets)):
            if i <= k:
                contribute = min(tickets[i], tickets[k])
            else:
                contribute = min(tickets[i], tickets[k]-1)
            time+= contribute
        return time