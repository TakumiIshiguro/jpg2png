import argparse
import shutil
import uuid
from pathlib import Path
from typing import Optional

# 拡張子の小文字集合で判定する
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".webp"}


def find_images(folder: Path):
    """指定フォルダ直下の画像ファイルを拡張子フィルタ付きでソート取得する。"""
    return sorted(
        [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS]
    )


def rename_images_to_integers(
    input_dir: Path, output_dir: Optional[Path], start: int = 1
):
    """
    画像ファイルを 1, 2, ... の整数ファイル名に付け替える。
    output_dir を指定すると元ファイルは残しつつコピーを出力し、
    指定しない場合は衝突を避けるため一時名を経由してその場でリネームする。
    """
    images = find_images(input_dir)

    if not images:
        print(f"No images found in {input_dir}")
        return

    if output_dir:
        output_dir.mkdir(parents=True, exist_ok=True)
        for idx, src in enumerate(images, start):
            dest = output_dir / f"{idx}{src.suffix.lower()}"
            if dest.exists():
                raise FileExistsError(f"Destination already exists: {dest}")
            shutil.copy2(src, dest)
            print(f"{src.name} -> {dest}")
        return

    # in-place リネームは一時ファイル名を使って衝突を回避する
    temp_paths = []
    for src in images:
        temp = src.with_name(f".rename_tmp_{uuid.uuid4().hex}{src.suffix}")
        src.rename(temp)
        temp_paths.append((src.name, temp, src.suffix.lower()))

    for idx, (orig_name, temp, suffix) in enumerate(temp_paths, start):
        dest = temp.with_name(f"{idx}{suffix}")
        temp.rename(dest)
        print(f"{orig_name} -> {dest}")


def main():
    parser = argparse.ArgumentParser(
        description="フォルダ内の画像ファイルを整数の連番ファイル名へリネームします。"
    )
    parser.add_argument(
        "input_dir",
        help="最初の位置引数で画像が入っているフォルダを指定してください",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="出力先フォルダを指定すると元ファイルを残したまま連番コピーを作成",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="連番の開始番号（デフォルト: 1）",
    )

    args = parser.parse_args()
    input_dir = Path(args.input_dir).expanduser().resolve()
    output_dir = Path(args.output).expanduser().resolve() if args.output else None

    rename_images_to_integers(input_dir, output_dir, start=args.start)


if __name__ == "__main__":
    main()
