

def is_palindrome(s:str) -> bool:
        #给定一个字符串 s，只保留里面的字母和数字，并且全部转成小写。
    new_s = []
    for ch in s:
        if ch.isalnum():
            new_s.append(ch.lower())
    if new_s == new_s[::-1]:
        return True
    else:
        return False




if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))
    print(is_palindrome("race a car"))
