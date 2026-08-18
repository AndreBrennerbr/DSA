class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False


class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.words = []

    def insert(self,key):
        current = self.root
        for c in key:
            index = ord(c) - ord("a")
            if current.children[index] is None:
                #print("criado nó para: ", c)
                current.children[index] = TrieNode()

            current = current.children[index]

        current.isEnd = True

    def search(self,key):
        current = self.root
        for c in key:
            index = ord(c) - ord("a")
            if current.children[index] is None:
                return False
            current = current.children[index]

        return current.isEnd

    def get_words_with_prefix(self, prefix):
        self.words = []
        node = self.existPrefix(self.root,prefix)
        if node is False:
            return node
        if node.isEnd:
            self.words.append(prefix)
        self.mountNodesAndReturnList(node,prefix)
        return self.words

    def mountNodesAndReturnList(self, node, prefix):
        for index, child in enumerate(node.children):
            if child is not None:
                char = chr(index + ord("a"))
                text = prefix + char

                if child.isEnd:
                    self.words.append(text)

                self.mountNodesAndReturnList(child, text)

    def existPrefix(self,current,prefix):
        for char in prefix:
            index = ord(char) - ord("a")
            if current.children[index] is None:
                return False
            current = current.children[index]
        return current