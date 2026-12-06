class WordDictionary:

    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        obj = self.trie
        for i, char in enumerate(word):
            if obj.get(char) is None:
                obj[char] = {}
            obj = obj[char]
        obj["+"] = {}

    def search(self, word: str) -> bool:
        return self.recursive_search(word, self.trie)

    def recursive_search(self, word: str, trie: dict[str, dict]) -> bool:
        obj = trie

        for i, char in enumerate(word):
            if char == ".":
                remaining_chars = word[i + 1:]

                for key in obj:
                    if key == "+":
                        continue
                    if self.recursive_search(remaining_chars, obj[key]):
                        return True
                return False
            if char not in obj:
                return False
            obj = obj[char]
        return "+" in obj
