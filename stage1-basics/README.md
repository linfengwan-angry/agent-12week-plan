# Stage 1 · Python 基础与实用脚本

本目录使用 `uv` 管理 Python 3.12 虚拟环境（`.venv`）。

## 环境准备

在 `stage1-basics` 目录下直接通过 `uv run` 运行脚本，会自动使用当前项目配置的 Python 3.12 虚拟环境：

```powershell
cd stage1-basics
uv run python --version
```

---

## 实用脚本清单

### 1. `batch_rename.py` — 批量重命名文件

- **用途**：扫描指定目录下的普通文件（自动跳过子文件夹和以 `.` 开头的隐藏文件），按文件名排序后统一重命名为 `前缀_001.原后缀` 格式（例如 `doc_001.txt`），重名自动跳过防覆盖，并捕获 `OSError` 异常。
- **输入**：通过命令行参数传入目标文件夹路径（如 `test_files`）和可选开关 `--dry-run`；默认前缀为 `doc`。
- **运行方式**：
  ```powershell
  cd stage1-basics
  # 预览模式（只打印不改名）
  uv run python batch_rename.py test_files --dry-run
  # 实际执行重命名
  uv run python batch_rename.py test_files
  ```
- **输出示例**：
  ```text
  找到的文件: [WindowsPath('test_files/doc_001.txt'), WindowsPath('test_files/doc_002.txt'), WindowsPath('test_files/doc_003.txt')]
  [预览]doc_001.txt -> doc_001.txt
  [预览]doc_002.txt -> doc_002.txt
  [预览]doc_003.txt -> doc_003.txt
  ```
- **关于 `--dry-run`（预览模式）**：加上 `--dry-run` 时只打印 `[预览] 旧名 -> 新名`，不改动磁盘文件；去掉 `--dry-run` 再真正执行重命名。

---

### 2. `my_word_count.py`（及独立默写版 `Re_word_count.py`）— 统计英文词频

- **用途**：读取英文 `.txt` 文件，全转小写、去除标点符号、按空白切词，使用 `collections.Counter` 统计词频，按**次数从多到少、次数相同时按字母 A→Z** 排序并输出前 N 个高频词；文件不存在时通过 `try/except FileNotFoundError` 友好提示。
- **输入**：脚本内默认读取 `sample.txt`（可通过函数参数 `top_n` 控制输出前 N 个词，无命令行 `--top` 参数）。
- **运行方式**：
  ```powershell
  cd stage1-basics
  uv run python my_word_count.py
  # 独立默写版（逐行格式化输出前 5 个词）：
  uv run python Re_word_count.py
  ```
- **输出示例**：
  ```text
  前5个最常见的词:
  1.the出现了8次
  2.and出现了5次
  3.python出现了5次
  4.is出现了2次
  5.step出现了2次
  ```

---

### 3. `csv_summary.py` — 读取 CSV 并做简单汇总

- **用途**：通过命令行参数接收 CSV 文件路径，使用 `csv.DictReader` 解析表头和每行数据，打印总行数和列名，并对 `score` 数值列计算**有效数量、总和、平均值、最大值、最小值**；遇到空值或非数字（如 `@`）通过 `try/except ValueError` 自动跳过并提示；缺少参数或文件不存在时给出友好提示。
- **输入**：命令行传入的 CSV 文件路径（如 `sample.csv`，包含 `name,score` 两列）。
- **运行方式**：
  ```powershell
  cd stage1-basics
  uv run python csv_summary.py sample.csv
  ```
- **输出示例**：
  ```text
  数值非法，自动跳过
  数值非法，自动跳过
  总共5行数据,列名如下： ['name', 'score']
  有效数量3、总和12.0、平均值（总和除以有效数量）4.0、最大值5.0、最小值3.0
  ```

---

## 算法与语法练习

| 文件 | 内容 | 运行命令 |
| :--- | :--- | :--- |
| `lc001_two_sum.py` | LeetCode 1. 两数之和（哈希表） | `uv run python lc001_two_sum.py` |
| `lc242_valid_anagram.py` | LeetCode 242. 有效的字母异位词（`Counter`） | `uv run python lc242_valid_anagram.py` |
| `lc049_group_anagrams.py` | LeetCode 49. 字母异位词分组（排序作字典 key） | `uv run python lc049_group_anagrams.py` |
| `lc217_contains_duplicate.py` | LeetCode 217. 存在重复元素（`set` 去重判重） | `uv run python lc217_contains_duplicate.py` |
| `lc125_valid_palindrome.py` | LeetCode 125. 验证回文串（`isalnum()` + `lower()` + 切片反转） | `uv run python lc125_valid_palindrome.py` |
| `student_demo.py` | Python 类基础练习（`Student` 类、`__init__`、方法） | `uv run python student_demo.py` |
