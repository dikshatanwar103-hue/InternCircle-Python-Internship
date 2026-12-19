filename = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        text = file.read().lower()

    words = text.split()

    count = {}

    for word in words:
        if word in count:
            count[word] += 1
        else:
            count[word] = 1

    print("\nWord Frequency:")

    for word, frequency in sorted(count.items(), key=lambda x: x[1], reverse=True):
        print(word, ":", frequency)

except FileNotFoundError:
    print("File not found!")

