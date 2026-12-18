"""Golden Retriever in Innocent Sofa-Fluff Denial entry: write the image to /output/entry.png."""
import os
import shutil

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"),
                os.path.join(OUT, "entry.png"))
print("entry.png written to", OUT)
