from collections import Counter

def group_anagrams(strs:list[str]) -> list[list[str]]:
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())
#写一个函数 group_anagrams(strs: list[str]) -> list[list[str]]
#测试输入：["eat", "tea", "tan", "ate", "nat", "bat"]
#预期输出包含 3 组：["bat"]、["nat", "tan"]、["ate", "eat", "tea"]（顺序无所谓）
#在 if __name__ == "__main__": 里调用并用 print(...) 打印结果。

if __name__ == "__main__":
    print("",group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
