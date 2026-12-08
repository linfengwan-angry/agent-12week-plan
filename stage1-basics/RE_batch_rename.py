from pathlib import Path

def batch_rename(folder:str , prefix:str, dry_run:bool = True ) -> None :

        dir_path = Path(folder)
        if not dir_path.exists() or not dir_path.is_dir():
            print(f"[错误]{folder}不存在")
            return

        files = []

        for item in dir_path.iterdir():
            if item.is_file() and not item.name.startswith("."):
                files.append(item)

        files.sort()
        print("找到的文件：",files)

        start_count = 0
        skip_count = 0

        for i , file in enumerate(files,start=1):
            new_name = f"{prefix}_{i:03d}{file.suffix}"
            new_path = file.parent/new_name

            if dry_run:
                print(f"[预览]{file.name} -> {new_name}")

            else:
                if new_path.exists():
                    skip_count += 1
                    print(f"文件已经存在 ->{new_name}")
                    continue

                try:
                    file.rename(new_path)
                    start_count += 1
                    print(f"[成功]{file.name} -> {new_name}")

                except OSError as e:
                    print(f"[重命名失败]{file.name}重命名出错:{e}")

        print(f"成功重命名{start_count}个，跳过{skip_count}个")

if __name__ == "__main__":
    batch_rename("test_files",prefix = "doc",dry_run = False)
