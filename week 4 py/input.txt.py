 open("input.txt", "r") as file:
    content = file.read()

word_count = len(content.split())

uppercase_content = content.upper()

 open("output.txt", "w") as file:
    file.write(uppercase_content)
    file.write("\n\n")
    file.write(f"WORD COUNT: {word_count}")

print("✅ File 'output.txt' created successfully with processed content.")
