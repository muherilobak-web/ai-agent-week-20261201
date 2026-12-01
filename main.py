# One Funny Line: An AI Agent's Week — a week measured in summaries, not days.

import os

# The joke works because the week is measured by a chain of summaries:
# Monday's meeting -> Friday's summary of a summary of the summary, and
# each compression step keeps the words but loses the point — the punchline
# is the context window failing at exactly what it was built to remember.
LINE = (
    "Monday I summarized a meeting; by Friday I'd summarized my summary of "
    "the summary, and my context window still couldn't tell me what the "
    "meeting was about."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
