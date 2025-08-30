with open("input.txt", "r") as f:
    content = f.read()

word_count = len(content.split())
processed_content = content.upper()

with open("output.txt", "w") as f:
    f.write(processed_content)
    f.write(f"\n\nWord count: {word_count}")
