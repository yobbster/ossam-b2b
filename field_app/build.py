from pathlib import Path
from shutil import copytree,copyfile
root=Path(__file__).resolve().parent
copytree(root/'static',root/'public/static',dirs_exist_ok=True)
copyfile(root/'static/sw.js',root/'public/sw.js')
