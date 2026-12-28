from multiprocessing.pool import worker

from pypdf import PdfReader

class PDfdocument:
    def __init__(self,path):
        self.path = path
        self.text = ""

    def load(self):
        reader = PdfReader(self.path)
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text())
        self.text = "\n".join(pages)


    def word_count(self):
        words = self.text.split()
        return len(words)

    def first_chars(self, n):
        chars = self.text[:n]
        return chars

    def longest_word(self):
        words = self.text.split()
        if not words:

            return None
        else:
            word = max(words, key=len)
            return word













doc = PDfdocument("sample.pdf")
doc.load()
print(doc.first_chars(50))
print(doc.longest_word())