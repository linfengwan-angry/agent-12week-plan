# 每日打卡与周记

> 习惯：每天写代码（哪怕 40 分钟不断线），每周日花 20 分钟写周记。

---

## 第 1 周（2026.12.07 ～ 2026.12.13）· Python 写顺

**本周目标**：装好开发环境 + 完成 3 个实用小脚本 + 建好 GitHub 仓库每天提交 + 3-4 道高频算法题。

### 每日记录
- **Day 0 / Day 1 前置（12.06 周日）**：
  - ✅ 初始化本地 Git 仓库，关联 GitHub 远程仓库（`linfengwan-angry/agent-12week-plan`）并完成首次推送
  - ✅ 在 `stage1-basics/` 用 `uv` 配好 Python 3.12.10 虚拟环境（`.venv`）
  - ✅ 动手写出 `stage1-basics/batch_rename.py` 前半部分（目录校验 + `pathlib` 筛选排序文件）并成功跑通
  - ✅ 记录 3 条踩坑经验到 `BUGLOG.md`
  - 🔜 下次接着写：`batch_rename.py` 第 3、4 块（`enumerate` 拼新文件名 + `dry_run` 预览与 `rename` 异常处理）+ 刷 LeetCode 1 两数之和
- **Day 1（12.07 周一）**：
  - ✅ 完成练手脚本 1：`stage1-basics/batch_rename.py`（支持 `dry_run` 预览、重名跳过防覆盖、`OSError` 异常处理，实测通过）
  - ✅ 完成第 1 道高频算法题：`stage1-basics/lc001_two_sum.py`（LeetCode 1 两数之和，哈希表 $O(n)$ 解法）
  - ✅ 记录 2 条新踩坑到 `BUGLOG.md`（根目录误跑 `uv run`、Python 3.7 vs 3.12 泛型注解报错）
  - ✅ 打通 Meta Muse AI 与 GitHub 仓库的同步链路
  - 🔜 明日计划（Day 2）：练手脚本 2（统计词频 `word_count.py`）+ LeetCode 242 有效的字母异位词
- **Day 2（12.08 周二）**：
  - ✅ 独立完成并默写通关练手脚本 2：`stage1-basics/my_word_count.py` & `Re_word_count.py`（`try/except` 读文件 + 去标点切词 + `Counter` + `sorted` 多条件排序）
  - ✅ 独立完成第 2 道高频算法题：`stage1-basics/lc242_valid_anagram.py`（LeetCode 242 有效的字母异位词，`Counter` 哈希对比 $O(n)$ 解法）
  - ✅ 建立 `AGENTS.md` 教学与批改规则，并在 `BUGLOG.md` 建立「高频易错点清单」
  - 🔜 明日计划（Day 3）：练手脚本 3（读取 CSV 并做简单汇总 `csv_summary.py`）+ 第 3 道高频算法题（LeetCode 49 字母异位词分组）
- **Day 3（12.09 周三）**：已打卡
  - ✅ 独立完成练手脚本 3：`stage1-basics/csv_summary.py`（`sys.argv` 参数校验 + `csv.DictReader` 读 CSV + `ValueError` 跳过脏数据 + 空列表兜底与汇总统计）
  - ✅ 独立完成第 3 道高频算法题：`stage1-basics/lc049_group_anagrams.py`（LeetCode 49 字母异位词分组，排序字符串作字典 key 分组）
  - 📝 **今日自己先写 & 排坑复盘**：
    - `csv_summary.py` 先自己搭出 5 步骨架，卡在 `with open` 作用域外遍历 `reader`、列表里存了原字符串而非 `float` 转换值、以及不带参数时 `sys.argv[1]` 越界；批改后移入 `with` 块、`append(val)` 并补齐 `len(sys.argv) < 2` 和 `else` 空列表提示，全部跑通。
    - `lc049_group_anagrams.py` 一开始自己尝试双层循环 + `Counter`，卡在 `range` 用错冒号及重复分组问题；改用单层循环 + `"".join(sorted(word))` 做字典 key + `list(groups.values())` 后顺利跑通，并理解了 `join` 和 `values()` 原理。
  - 🔜 明日计划（Day 4）：补齐 `stage1-basics/README.md`（把 3 个脚本的使用方法写清）+ 复习 Python 类（`class`）基础 + 选刷第 4 道数组/哈希题（或预装下周要用的 Apifox）
- **Day 4（12.10 周四）**：已打卡
  - ✅ 补齐 `stage1-basics/README.md`（写清 3 个实用脚本的用途、运行方式、输入输出示例与算法练习清单）
  - ✅ 复习 Python 类基础：独立写出 `stage1-basics/student_demo.py`（`Student` 类、`__init__`、`info_show` 与小改动练习 `is_pass()`，顺手踩坑并掌握了方法调用必须加 `()`）
  - ✅ 完成第 4 道高频算法题：`stage1-basics/lc217_contains_duplicate.py`（LeetCode 217 存在重复元素，零语法错误一遍写通，用 `set` 去重对比长度）
  - 🎉 **第 1 周核心编码任务（3 个实用脚本 + 4 道高频算法题 + Python 基础复习 + README）已全部达标！**
  - 🔜 接下来（Day 5 / 周末）：安装剩余工具（Apifox、Docker Desktop）+ 复习默写巩固，准备开启第 2 周 FastAPI！
- **Day 5（12.11 周五）**：已打卡
  - 📌 **2026-12-11 方向决策记录**：项目二确定改为 **多步规划型论文阅读 Agent**（LangGraph 拆节点：研究问题 → 拆计划 → 搜论文 → 抓取 → 提取关键信息 → 横向对比 → 生成综述表格，复用项目一文档处理，5 篇论文人工核对评测），原因是为了与项目一（RAG 知识库问答）拉开区分，重点展示多步规划、工具调用、可追踪日志与失败处理能力。
  - ✅ **环境全部配齐并验证通过**：
    - 安装 **Apifox**（2.8.55），成功发送 `GET https://httpbin.org/get` 返回 `200` 与 JSON；
    - 开启 **WSL2** 并安装 **Docker Desktop**（29.10.1），实测运行 `docker run hello-world` 输出 `Hello from Docker!`。
  - ✅ **第 1 周闭卷默写巩固**：不看原代码重写 `stage1-basics/Re_csv_summary.py` 与 `stage1-basics/Re_lc217_contains_duplicate.py` 并全部跑通（高频易错点 `except`、冒号、`__main__` 零失误；踩坑 `csv.DictReader(file)` 传错文件名字符串导致 `KeyError`，已记入 `BUGLOG.md`）。
  - ✅ **预习第 2 周 FastAPI 基础概念**（是什么、最小接口长什么样、为什么学）。
  - 🎉 **第 1 周清单 7/7 全部达标！** 下周正式开启 **第 2 周 · FastAPI 做接口**。
- **Day 6（12.12 周六）**：已打卡
  - ✅ 给 `stage1-basics/batch_rename.py` 接入 `argparse`，支持命令行传入目标目录和 `--dry-run` 开关，不再在入口写死 `dry_run=False`，验证通过。
  - ✅ 修正 `stage1-basics/README.md` 中词频脚本名称与参数说明（改为 `my_word_count.py` / `Re_word_count.py`，去掉不存在的 `--top`），并同步更新 `batch_rename.py` 的命令行跑法。
  - ✅ 独立完成第 5 道高频算法题：`stage1-basics/lc125_valid_palindrome.py`（LeetCode 125 验证回文串，`isalnum()` + `lower()` 清洗后用切片 `[::-1]` 正反对比，两组用例全部跑通）。
  - 📝 **今日排坑复盘**：`argparse` 练习时曾把 `args.folder` 误写进 `def` 函数定义里，理清了“定义函数 vs 调用函数”的区别；写 `lc125` 时遇到整体多缩进、漏冒号、中文冒号 `：`、`.lower()` 未存返回值，逐一排查修好并记入 `BUGLOG.md`。
- **Day 7（12.13 周日）**：待打卡

### 第 1 周周记
- **这周完成了什么**：
- **卡在哪些地方**：
- **下周重点是什么**：
