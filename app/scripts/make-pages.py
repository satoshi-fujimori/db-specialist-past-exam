"""問題冊子PDFから、アプリで表示するページ画像を作る。

json/*.json が参照しているページだけを public/pages/<PDF名>/<ページ>.png に出力する。
必要なもの: Python 3 と poppler（pdftoppm コマンド）
使い方（app フォルダで）: python scripts/make-pages.py
"""
import json
import subprocess
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
ROOT = APP.parent

for json_path in sorted((ROOT / "json").glob("*.json")):
    for problem in json.loads(json_path.read_text(encoding="utf-8"))["problems"]:
        pdf = ROOT / "pdf" / problem["question_pdf"]
        out_dir = APP / "public" / "pages" / pdf.stem
        out_dir.mkdir(parents=True, exist_ok=True)
        for page in problem["pages"]["notation_rules"] + problem["pages"]["question"]:
            out = out_dir / f"{page:02d}"
            if out.with_suffix(".png").exists():
                continue
            subprocess.run(
                ["pdftoppm", "-r", "130", "-gray", "-png", "-f", str(page), "-l", str(page),
                 "-singlefile", str(pdf), str(out)],
                check=True,
            )
    print("done:", json_path.name)
