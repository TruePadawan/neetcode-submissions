class PrefixTree:

    def __init__(self):
        self.trie = {}

    def insert(self, word: str) -> None:
        obj = self.trie
        for char in word:
            if obj.get(char) is None:
                obj[char] = {}
            obj = obj[char]
        obj["+"] = {}

    def search(self, word: str) -> bool:
        obj = self.trie
        for char in word:
            if char not in obj:
                return False
            obj = obj[char]
        return obj.get("+") is not None

    def startsWith(self, prefix: str) -> bool:
        obj = self.trie
        for char in prefix:
            if obj.get(char) is None:
                return False
            obj = obj[char]
        return True
