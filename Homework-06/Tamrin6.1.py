f = open(file="artificial_intelligence.txt", mode="r", encoding="utf-8")
content = f.read()
f.close()

count = 0
for character in content:
    if character.isdigit():
        count += 1

print("Number of numeric characters:", count)