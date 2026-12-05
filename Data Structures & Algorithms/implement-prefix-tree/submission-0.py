class PrefixTree:

    def __init__(self):
        self.trie = {}

    def insert(self, word: str) -> None:
        obj = self.trie
        for char in word:
            if obj.get(char) is None:
                obj[char] = {}
            obj = obj[char]
        obj[word] = True

    def search(self, word: str) -> bool:
        obj = self.trie
        for char in word:
            if obj.get(char) is None or len(obj.keys()) == 0:
                return False
            obj = obj[char]
        return obj.get(word) is True

    def startsWith(self, prefix: str) -> bool:
        obj = self.trie
        for char in prefix:
            if obj.get(char) is None:
                return False
            obj = obj[char]
        return len(obj.keys()) > 0

