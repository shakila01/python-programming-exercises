try:
    f = open(file="names.txt", mode="r")
    names = f.readlines()

    # 1. Count the number of names
    print("Number of names:", len(names))

    # 2. Check if Rose exists
    found = False
    for name in names:
        if name.strip() == "Rose":
            found = True

    if found == True:
        print("Rose exists in the file.")
    else:
        print("Rose does not exist in the file.")

    # 3. Find names starting with M/m
    m_names = []
    for name in names:
        if name.strip().lower().startswith("m"):
            m_names.append(name.strip())

    print("Names starting with M/m:", m_names)

    # 4. Write names ending with 'a' to a file
    f2 = open(file="a_names.txt", mode="w")
    for name in names:
        name = name.strip()
        if name.lower().endswith("a"):
            f2.write(name + "\n")

    print("Names ending with 'a' saved to a_names.txt")

except FileNotFoundError:
    print("File not found!")