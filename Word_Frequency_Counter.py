# Word Frequency Counter

text = input("Please enter a paragraph of text: ")

# 忽略大小写
text = text.lower()

# 按空格拆分成单词
words = text.split()

# 创建字典统计词频
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# 按出现次数从高到低排序
sorted_words = sorted(
    word_count.items(),
    key=lambda item: item[1],
    reverse=True
)

print("\nWord Frequency Statistics:")
print("-" * 30)

for word, count in sorted_words:
    print(f"{word}: {count}")