# Stage 1 · Python 基础与实用脚本

本目录使用 `uv` 管理 Python 3.12 虚拟环境（`.venv`）。

## 环境准备

在 `stage1-basics` 目录下直接通过 `uv run` 运行脚本，会自动使用当前项目配置的 Python 3.12 虚拟环境：

```powershell
cd stage1-basics
uv run python --version
```

---

## 脚本清单

### 1. `batch_rename.py` — 批量重命名文件

**功能说明**：
- 扫描指定目录下的普通文件（自动跳过子文件夹和以 `.` 开头的隐藏文件），按文件名排序后统一重命名为 `前缀_001.原后缀` 格式（例如 `doc_001.txt`）。
- 重命名前会检查目标文件是否已存在，若已存在则自动跳过，避免覆盖已有文件。
- 使用 `try ... except OSError` 捕获权限或文件占用异常，防止单个文件失败导致整个脚本中断。

**运行方式**：

```powershell
cd stage1-basics
uv run python batch_rename.py
```

**关于 `dry_run`（预览模式 / `--dry-run` 思路）**：
- `batch_rename(folder, prefix, dry_run=True)` 默认开启 `dry_run=True`（预览模式）。
- **预览模式（`dry_run=True`）**：只会在终端打印 `[预览] 旧文件名 -> 新文件名`，**不会真正修改硬盘上的文件**，用于批量改名前确认规则无误、防止误操作。
- **执行模式（`dry_run=False`）**：确认预览结果无误后，将 `__main__` 中的 `dry_run` 改为 `False` 再运行，才会真正执行重命名。

---

### 2. `lc001_two_sum.py` — 算法练习（LeetCode 1. 两数之和）

哈希表（`dict`）$O(n)$ 解法练习。

```powershell
cd stage1-basics
uv run python lc001_two_sum.py
```
