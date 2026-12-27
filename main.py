import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
os.makedirs("/output", exist_ok=True)
assert os.path.getsize(src) <= 1048576, "card over 1 MiB gate"
shutil.copyfile(src, "/output/entry.png")
print("wisp card written")
