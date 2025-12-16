file = open("Example.txt", "r")
Counter = 0
Content = file.read()
Colist = Content.split("\n")

for i in Colist:
    if i:
        Counter += 1

print("Number of non-empty lines:", Counter)
print(Counter)

