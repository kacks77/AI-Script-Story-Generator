import markovify

class MarkovGenerator:
    def __init__(self, corpus_path):
        with open(corpus_path, "r", encoding="utf-8") as f:
            text = f.read()
        self.model = markovify.NewlineText(text, state_size=2)

    def generate(self, title="Untitled", length="short"):
        lines_count = {"short": 12, "medium": 28, "long": 60}.get(length, 12)
        lines = []
        for _ in range(lines_count):
            s = self.model.make_sentence(tries=100)
            if s:
                lines.append(s)
        return f"Title: {title}\n\n" + "\n".join(lines)