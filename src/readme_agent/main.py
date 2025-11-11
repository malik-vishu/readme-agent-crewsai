import sys
import warnings
import os
from datetime import datetime

from readme_agent.crew import ReadmeAgent

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def get_multiline_input(prompt="👉 Enter your weekly progress text (finish with empty line):"):
    """Helper to capture multiline user input until an empty line is entered."""
    print(prompt)
    lines = []
    while True:
        try:
            line = input()
        except EOFError:  # Handle Ctrl+D / Ctrl+Z gracefully
            break
        if line.strip() == "":
            break
        lines.append(line)
    return "\n".join(lines)


def get_text_from_user():
    """
    Prompt user to enter either:
    - a file path (ending in .txt), OR
    - direct one-line text, OR
    - press Enter to type multiline input.
    """
    raw = input("📄 Enter path to .txt file OR paste text (Enter for multiline): ").strip()

    if raw == "":
        # Fallback to multiline input
        text = get_multiline_input()
    elif os.path.exists(raw) and raw.endswith(".txt"):
        # Load from file
        with open(raw, "r") as f:
            text = f.read().strip()
        print(f"✅ Loaded text from file: {raw}")
    else:
        # Treat as direct one-line text
        text = raw

    if not text:
        raise ValueError("❌ No text provided.")

    return text


def run():
    """
    Run the crew to generate a README from weekly progress text.
    """
    text = get_text_from_user()
    file_name = input("📂 Enter output filename (without extension): ").strip()
    if not file_name:
        raise ValueError("❌ No filename provided.")

    inputs = {"text": text, "file_name": file_name}

    try:
        ReadmeAgent().crew().kickoff(inputs=inputs)
        print(f"✅ README generated successfully at output/{file_name}.md")
    except Exception as e:
        raise Exception(f"❌ An error occurred while running the crew: {e}")


if __name__ == "__main__":
        run()
