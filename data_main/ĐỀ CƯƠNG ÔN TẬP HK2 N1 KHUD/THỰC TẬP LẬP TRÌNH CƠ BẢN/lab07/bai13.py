s = input("Nhập vào chuỗi ký tự: ")
dict = {}
for i in range(len(s)):
    for j in range(i, len(s)):
        word = s[i:j+1]
        if word in dict:
            dict[word] += 1
        else:
            dict[word] = 1
print("Từ điển:", dict)