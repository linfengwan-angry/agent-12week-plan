from pathlib import Path
import argparse


def batch_rename(folder: str, prefix: str, dry_run: bool = True) -> None:
    #检查目录
    dir_path = Path(folder)
    if not dir_path.exists() or not dir_path.is_dir():
        print(f"错误:目录{folder}不存在")
        return
    #筛选并排序文件
    files = []
    for item in dir_path.iterdir():
        if item.is_file() and not item.name.startswith("."):
            files.append(item)

    files.sort()
    print("找到的文件:",files)

    #生成新文件名
    for i, file in enumerate(files,start=1):
        new_name = f"{prefix}_{i:03d}{file.suffix}"
        new_path = file.parent /new_name

        if dry_run:
            print(f"[预览]{file.name} -> {new_name}")
        else:
            if new_path.exists():
                print(f"[跳过] 目标文件已存在:{new_name}")
                continue
            try:
                file.rename(new_path)
                #改名成功才打印
                print(f"[成功]{file.name} -> {new_name}")
            except OSError as e:
                print(f"[失败]{file.name}重命名出错:{e}")



if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="批量重命名文件")
    parser.add_argument("folder", help="目标文件夹路径")
    parser.add_argument("--dry-run", action="store_true", help="只预览不实际重命名")
    args = parser.parse_args()
    batch_rename(args.folder, prefix = "doc",dry_run=args.dry_run)