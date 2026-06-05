with open("my_score.txt", "w") as f:
    f.write("Math 85\n")
    f.write("English 90\n")
    f.write("Science 98\n")

with open("my_score.txt", "r") as f:
    content = f.read()

with open("my_score.txt", "r") as f:
    for line in f:
        print("Subject : " , line.strip())