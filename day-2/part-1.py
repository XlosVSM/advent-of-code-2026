from pathlib import Path

input = Path("input.txt").read_text()
pattern = list("roygbv")
input_index = 0
output = 0

for colour in pattern:
    while input_index < len(input) and input[input_index] != colour:
        input_index += 1
        output += 1

    input_index += 1
    output += 1

print(f"Distance to travel: {output}")
