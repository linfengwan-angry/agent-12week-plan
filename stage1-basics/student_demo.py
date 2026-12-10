

class Student:
    def __init__(self,name,score):
        self.name = name
        self.score = score
    def info_show(self):
        print(self.name)
        print(self.score)
    def is_pass(self):
        if self.score > 60 or self.score == 60 :
            return True
        else:
            return False

if __name__ == "__main__":
    s1 = Student("小明",78)
    s2 = Student("小刚",91)
    s1.info_show()
    s2.info_show()
    print(s1.is_pass())
    print(s2.is_pass())
