

list = []

for i in range(5):
    word = input(f"Enter your {i} word:")
    list.append(word)

print(list)

while True:
    searchword = input("Enter the word you would like to search for")
    print(f"The index location value is located at {list.index(searchword)}")



