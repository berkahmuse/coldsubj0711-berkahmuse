# Entry: pain to outcome, minus the hated cost (155 chars, 23 words; gate 280).
# Deterministic; writes /output/entry.txt.
import os

PARTS = ['Formula:', 'Quick', 'idea:', '[pain', 'point]', 'to', '[outcome]', 'without', '[hated', 'cost]\nExample:', 'Quick', 'idea:', 'churn', 'emails', 'to', '12', 'saved', 'accounts', 'monthly', 'without', 'extra', 'headcount']


def render() -> str:
    joined = " ".join(PARTS)
    return joined.strip(" ")


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
