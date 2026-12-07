from pathlib import Path

def batch_rename(folder: str, prefix: str, dry_run: bool = True) -> None:
    #检查目录
    dir_path = Path(folder)
    if not dir_path.exists() or not dir_path.is_dir():
        print(f"错误:目录{folder}不存在")
        return


    #筛选并排序文件
    files = []
    for item in dir_path.iterdir():
        if item.is_file():
            files.append(item)

    files.sort()
    print("找到的文件:",files)

    #生成新文件名


    #安全预览与重命名

if __name__ == "__main__":
    batch_rename("test_files", prefix="doc", dry_run=True)