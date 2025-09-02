import os
import glob
from PIL import Image

def rename_and_convert_images(input_dir, output_dir):
    """
    input_dir: jpgファイルが入っているフォルダ
    output_dir: 変換後のpngを保存するフォルダ
    """

    # 出力フォルダを作成（存在しない場合）
    os.makedirs(output_dir, exist_ok=True)

    # jpgファイル一覧を取得（例: 20240902_153045.jpg）
    jpg_files = sorted(glob.glob(os.path.join(input_dir, "*.jpg")))

    for i, jpg_file in enumerate(jpg_files, start=1):
        # 出力ファイル名 (1.png, 2.png, ...)
        new_name = f"{i}.png"
        output_path = os.path.join(output_dir, new_name)

        # 画像を開いてpng形式で保存
        with Image.open(jpg_file) as img:
            img.save(output_path, "PNG")

        print(f"{jpg_file} → {output_path}")

    print(f"\n{len(jpg_files)} 枚の画像を変換しました。")


if __name__ == "__main__":
    # 使用例: カレントディレクトリ内の "input" フォルダから "output" フォルダへ変換
    input_dir = "./3F_test2"
    output_dir = "./output/3F_test2"
    rename_and_convert_images(input_dir, output_dir)

