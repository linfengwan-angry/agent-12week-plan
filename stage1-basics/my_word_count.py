from pathlib import Path
import string
from collections import Counter

def word_count(file_name:str ,top_n: int=10 ) -> None:
    file_path = Path(file_name)
#读文件防崩溃
    try:
        text = Path(file_path).read_text(encoding="utf-8")
    except FileNotFoundError:
        print("[错误]文件不存在")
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
    sorted_words = sorted(counts.items(), key = lambda item:(-item[1],item[0]))

#打印前 N 个

    top_words = sorted_words[:top_n]
    print("前 10 个最常见的词和次数:",top_words)

if __name__ == "__main__":
    word_count("sample.txt")
