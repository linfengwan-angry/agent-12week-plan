import string
from pathlib import Path
from collections import Counter

def word_count(files:str, top_n:int=10) -> None:
    file_path = Path(files)
#读文件防崩溃
    try:
        text = file_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("文件不存在")
        return

#清洗文本并切词
    #转小写
    text = text.lower()
    #去掉标点符号
    for ch in string.punctuation:
        text = text.replace(ch," ")

    #按空白切分成一个个单词
    words = text.split()


#统计词频
    #计数字典
    counts = Counter(words)

    #排序
    sorted_words = sorted(counts.items(),key = lambda item : (-item[1],item[0]))

    #打印前 N 个
    top_words = sorted_words[:top_n]
    print(f"前{top_n}个最常见的词:")
    for rank,(word,count) in enumerate(top_words,start=1):
        print(f"{rank}.{word}出现了{count}次")

if __name__ == "__main__":
    word_count("sample.txt",top_n=5)
