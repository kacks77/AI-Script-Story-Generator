import json
import random

class TemplateGenerator:
    def __init__(self, templates_path):
        with open(templates_path, "r", encoding="utf-8") as f:
            self.templates = json.load(f)

    def _choose_template(self, length):
        options = [t for t in self.templates if length in t.get("lengths", [])]
        if not options:
            options = self.templates
        return random.choice(options)

    def generate(self, title="Untitled", length="short"):
        tpl = self._choose_template(length)
        script = tpl["body"]
        script = script.replace("{{TITLE}}", title)
        script = script.replace("{{PROTAG}}", random.choice(tpl.get("protagonists", ["Alex", "Sam", "Maya", "Rohit"])))
        script = script.replace("{{ANTAG}}", random.choice(tpl.get("antagonists", ["The System", "Noise", "A Stranger", "Time"])))
        return f"Title: {title}\n\n{script}"