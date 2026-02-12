total_lines = []
core_coordinates = []
with open("sample.swc") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("#") and len(line) > 0:
            parts = line.split()
            x = float(parts[2])
            y = float(parts[3])
            z = float(parts[4])
            total_lines.append(parts)
            core_coordinates.append([x, y, z])
            
# i = 0
# j = 0     
# while i < len(core_coordinates):
#     # ["0", "0", "0"]
#     #access the first item in list
#     while j < len(core_coordinates[i]):
#         core_coordinates[i][j] = float(core_coordinates[i][j])
#         j += 1
#     i += 1
#     j = 0

print("\n--- Generating NeuroML Output ---")
print("<morphology id=\"morph1\">")

# Loop through your saved points and print them as XML tags
for p in core_coordinates:
    # p[0] is x, p[1] is y, p[2] is z
    print(f'    <point x="{p[0]}" y="{p[1]}" z="{p[2]}"/>')

print("</morphology>")