# 报错与失败案例记录本（面试素材库）

> 面试官最爱问：“你在做项目时哪里失败过？怎么排查、怎么改的？”
> 每次遇到报错、模型乱答、工具选错、接口超时，按下面模板记下来。

## 记录模板

### [日期] 简短标题（例如：RAG 切分导致表格信息截断）
- **现象**：发生了什么报错或错误输出？
- **排查过程**：怎么定位到根因的？
- **解决方案**：怎么改的？改完后效果如何？
- **可复用经验**：下次如何避免？

---

## 记录列表

### [2026-12-06] 在用户主目录误执行 `git init` 导致 `git status` 刷屏报错
- **现象**：执行 `git init` 后运行 `git status`，终端出现大量系统目录 `Permission denied` 警告，并列出桌面、下载、文档等大量红色未追踪文件。
- **排查过程**：检查终端提示符路径，发现当前位于 `C:\Users\86182`（Windows 用户主目录），而不是项目工作区 `agent-12week-plan`。
- **解决方案**：在未执行 `git add` 的情况下，直接用 `Remove-Item -Recurse -Force C:\Users\86182\.git` 删除误建的 `.git` 目录，再 `cd` 进入项目目录重新 `git init`。
- **可复用经验**：执行 `git init` 或任何批量命令前，先确认终端当前工作路径；`git add` 之前一定要先跑 `git status` 检查变更范围，发现异常及时止损。

### [2026-12-06] PowerShell 执行 `git commit` 时出现 `>>` 且无输出
- **现象**：输入 `git commit -m ...` 回车后命令没有执行，行首变成 `>>`，继续输入 `git log --oneline` 也没有输出。
- **排查过程**：检查输入的命令发现误粘贴了 3 个双引号（`"chore: init "chore: init ..."`），双引号未成对闭合，PowerShell 进入了多行续行等待模式（`>>`）。
- **解决方案**：按 `Ctrl + C` 取消当前未完成的输入，重新输入引号成对闭合的 `git commit -m "..."` 命令。
- **可复用经验**：终端里看到 `>>` 或 `>` 提示符时，说明上一条命令有未闭合的引号或括号，直接 `Ctrl + C` 打断重来即可。

### [2026-12-06] Python 报错 `IndentationError: expected an indented block`
- **现象**：运行 `batch_rename.py` 时在 `if __name__ == "__main__":` 处报 `IndentationError`。
- **排查过程**：查看第 38 行，发现 `if ...:` 冒号后面没有写缩进的代码体。
- **解决方案**：在 `if __name__ == "__main__":` 下一行缩进 4 个空格，补上函数调用 `batch_rename(...)`。
- **可复用经验**：Python 靠缩进而不是 `{}` 划分代码块，凡是以冒号 `:` 结尾的语句（`def` / `if` / `for` / `try`），下面必须至少跟一行缩进代码（暂时不想写可以用 `pass` 占位）。

### [2026-12-07] 在根目录运行 `uv run python batch_rename.py` 报错找不到文件
- **现象**：报 `can't open file '.../agent-12week-plan/batch_rename.py': [Errno 2] No such file or directory`，且 `uv` 调用了全局 `cpython-3.14` 而非 3.12 虚拟环境。
- **排查过程**：终端当前路径在项目根目录 `agent-12week-plan`，而脚本、`pyproject.toml` 和 `.venv` 都在子目录 `stage1-basics` 下。
- **解决方案**：先执行 `cd stage1-basics` 进入对应子项目目录，再运行 `uv run python batch_rename.py`。
- **可复用经验**：运行脚本或 `uv run` 前先看一眼终端左侧路径；`uv` 会根据当前目录的 `pyproject.toml` 和 `.venv` 决定用哪个 Python 环境。

### [2026-12-07] 运行 `lc001_two_sum.py` 报错 `TypeError: 'type' object is not subscriptable`
- **现象**：在 `def two_sum(nums: list[int], target: int) -> list[int]:` 处报 `TypeError: 'type' object is not subscriptable`。
- **排查过程**：该报错出现在 Python 3.8 及以下版本（不支持直接写 `list[int]` 泛型注解，Python 3.9+ 才原生支持）。原因是直接点了编辑器默认运行按钮，调用了系统全局的旧版 Python 3.7.8，而非项目里的 3.12 虚拟环境。
- **解决方案**：在 `stage1-basics` 目录的终端里改用 `uv run python lc001_two_sum.py` 执行，走 `.venv` 中的 Python 3.12。
- **可复用经验**：以后统一在对应项目目录的终端用 `uv run python xxx.py` 运行脚本，避免编辑器误调系统旧版 Python。
