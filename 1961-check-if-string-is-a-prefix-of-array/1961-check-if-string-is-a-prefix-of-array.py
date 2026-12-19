class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(s)
        new_word=""
        for word in words:
            new_word+=word
            if new_word == s:
                return True
            if len(new_word)>=n:
                return False

        return False
