from collections import Counter

def is_anagram(s: str, t: str) -> bool:
    s_count = Counter(s)
    t_count = Counter(t)



    if s_count == t_count :
        return True
    else :
        return False

#判断两个字符串 s 和 t 是不是字母异位词（每个字母出现的次数完全一致，只是顺序不同）。
#是就返回 True，不是就返回 False。
#在脚本入口 if __name__ == "__main__": 里自己写 2 个测试打印：
if __name__ == "__main__":

    print(is_anagram("anagram", "nagaram") )#→ 预期输出 True
    print(is_anagram("rat", "car") )#→ 预期输出 False