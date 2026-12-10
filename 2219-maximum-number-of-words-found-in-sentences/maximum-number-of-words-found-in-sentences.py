class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_count = 0
        for item in sentences:
            if item.count(" ") + 1 > max_count:
                max_count = item.count(" ") + 1
        return max_count