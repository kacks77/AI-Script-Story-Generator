#!/usr/bin/env python3
import argparse
import os
from generators.gemini_generator import GeminiGenerator
from generators.template_generator import TemplateGenerator
from generators.markov_generator import MarkovGenerator

def parse_args():
    parser = argparse.ArgumentParser(description="AI Short-Film Script/Story Generator")
    parser.add_argument("--mode", choices=["gemini", "template", "markov"], default="template",
                        help="Select generation mode: gemini (AI), template, or markov")
    parser.add_argument("--title", default="Untitled", help="Title of the short film or story")
    parser.add_argument("--length", choices=["short", "medium", "long"], default="short",
                        help="Desired story length")
    parser.add_argument("--output", help="Save output to file (optional)")
    return parser.parse_args()

def main():
    args = parse_args()

    if args.mode == "gemini":
        gen = GeminiGenerator()
    elif args.mode == "markov":
        gen = MarkovGenerator(corpus_path=os.path.join("data", "corpus.txt"))
    else:
        gen = TemplateGenerator(os.path.join("data", "templates.json"))

    script = gen.generate(title=args.title, length=args.length)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(script)
        print(f"✅ Script saved to {args.output}")
    else:
        print("\n--- GENERATED SCRIPT ---\n")
        print(script)

if __name__ == "__main__":
    main()