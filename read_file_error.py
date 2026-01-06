try:
    print("reading file content:")
    file = open("file3.txt","r")
    line = 1
    for a in file:
        print(f"line {line}: {a.strip()}")
        line = line+1

    file.close()
except FileNotFoundError:
    print("file not found")