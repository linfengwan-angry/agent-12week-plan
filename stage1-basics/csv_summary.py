import sys
import csv

def csv_summary(files):
#第 1 步：拿到命令行传进来的 CSV 文件名 导入 argparse（或 sys 里的 sys.argv），
# 读取用户在终端敲命令时传入的那个文件名（比如 sample.csv）。

#第 2 步：安全打开文件并用 csv 模块读取 把打开文件放进 try ... except FileNotFoundError: 里，
# 文件不存在就打印友好提示并直接结束，不让程序崩。 打开后，推荐用 csv.DictReader 来读：
    try:
        with open(files,encoding="utf-8",newline="") as f:
            reader = csv.DictReader(f)
            row_count = 0
            able_score = []
            for row in reader:
                row_count += 1
                try:
                    val = float(row["score"])
                    able_score.append(val)
                except ValueError:
                    print("数值非法，自动跳过")
    except FileNotFoundError:
        print("文件不存在")
        return
#它会自动把 CSV 第一行识别成列名（通过 .fieldnames 就能拿到所有列名）；
#它会把后面的每一行数据自动转成字典（比如 {"name": "小明", "score": "90"}），
# 取分数只要按列名取就行，不用数第几列。

#第 3 步：逐行遍历，挑出合法的数字 准备一个记录总行数的变量，
# 再准备一个空列表专门存合法的分数。 遍历每一行时：
#试着用 float(...) 把它转成小数，套在 try ... except ValueError: 里：
##转换成功 → 加入合法分数列表；
#遇到空值或 "abc" 这种非数字，float(...) 会触发 ValueError → 在 except 里打印一句提示并跳过这一行。


#第 4 步：打印数据概览 打印出“总共有多少行数据”以及“有哪些列名”。
    print(f"总共{row_count}行数据,列名如下：",reader.fieldnames)
#第 5 步：算汇总指标并打印 先判断合法分数列表是不是空的（防止全是脏数据时除以 0 报错）。 不为空时，
# 直接用 Python 自带的内置函数 len()、sum()、max()、min()，就能轻松算出：
# 有效数量、总和、平均值（总和除以有效数量）、最大值、最小值并打印出来。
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
