import sys
import csv

#通过命令行 sys.argv 接收 CSV 文件名；如果参数不够（len(sys.argv) < 2），打印用法提示并退出。
def csv_summary(file:str):

#用 try ... except FileNotFoundError: + with open(...) + csv.DictReader 安全读文件。
    try:
       with open(file,encoding = "utf-8",newline="") as f:
           reader = csv.DictReader(f)
           able_score = []
           row_count = 0
           for row in reader:
               row_count += 1
               try:
                   val = float(row["score"])
                   able_score.append(val)
               except ValueError:
                   print("数值非法")

    except FileNotFoundError:
        print("文件不存在")
        return

#在 with 块里遍历每一行：统计总行数，把 score 列用 float(...) 转成数字放进列表，遇到空值或非数字用 ValueError 捕获并跳过提示。
#打印总行数和列名；如果有效分数列表不为空，算出并打印有效数量、总和、平均值、最大值、最小值；如果为空，给出友好提示。
    print(f"总共{row_count}行数据,列名如下：",reader.fieldnames)

    if able_score:
        print(f"有效数量{len( able_score)}、总和{sum( able_score)}、"
          f"平均值（总和除以有效数量）{sum( able_score)/len( able_score)}、"
          f"最大值{max( able_score)}、最小值{min( able_score)}")
    else:
        print("没有有效分数，无法计算汇总")



if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python csv_summary.py sample.csv")
        sys.exit(1)
    csv_summary(sys.argv[1])