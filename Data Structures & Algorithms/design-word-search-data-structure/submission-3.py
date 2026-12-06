class WordDictionary:

    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        obj = self.trie
        for i, char in enumerate(word):
            if obj.get(char) is None:
                obj[char] = {}
            if i == len(word) - 1:
                obj["+"] = {}
            obj = obj[char]

    def search(self, word: str) -> bool:
        trie_subtree = self.trie
        for i, char in enumerate(word):
            if char == ".":
                remaining_chars = word[i + 1:]
                if not remaining_chars:
                    return trie_subtree.get("+") is not None
                for key in trie_subtree:
                    if self.recursive_search(remaining_chars, trie_subtree[key]):
                        return True
                return False
            else:
                if trie_subtree.get(char) is None or len(trie_subtree.keys()) == 0:
                    return False
                if i == len(word) - 1:
                    return trie_subtree.get("+") is not None
                trie_subtree = trie_subtree[char]
        return False

    def recursive_search(self, word: str, trie: dict[str, dict]) -> bool:
        obj = trie

        for i, char in enumerate(word):
            if char == ".":
                remaining_chars = word[i + 1:]
                if not remaining_chars:
                    return obj.get("+") is not None
                for key in obj:
                    if self.recursive_search(remaining_chars, obj[key]):
                        return True
                return False
            else:
                if obj.get(char) is None or len(obj.keys()) == 0:
                    return False
                if i == len(word) - 1:
                    return obj.get("+") is not None
                obj = obj[char]
        return False
