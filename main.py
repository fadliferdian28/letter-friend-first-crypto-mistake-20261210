import os

# One short letter (504 chars, inside the 700 cap), written to entry.txt.
LETTER = """Hey —

I know how tonight feels. You bought in because the group chat was celebrating, and now the number is smaller than what you put in, and it feels like you did something stupid in front of everyone.

You didn't. You paid for a lesson most people pay a lot more for: never buy a story you can't explain back to yourself in one sentence.

The money stings, but it doesn't decide anything about you. Sleep on it. Tomorrow, write down what you'd do differently — then keep going, slower this time.

— Me"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
