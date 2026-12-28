class PDfdocument:
    def __init__(self,path):
        self.path = path
        self.text = ""

    def load(self):
        with open(self.path, encoding='utf-8') as f:
            self.text = f.read()

    def word_count(self):
        words = self.text.split()
        return len(words)


test = PDfdocument("mbox.txt")
test.load()
print(test.word_count())