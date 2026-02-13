import os
import subprocess
import sys


def run_decktape(fl):
    cmd = [
        "decktape",
        "reveal",
        f"_site/slides/{fl}.html",
        f"_site/slides/{fl}.pdf",
    ]
    try:
        subprocess.run(cmd, check=True)
        print("PDF generated successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")


def process_class(i):
    filename = f"slides/class{i:01d}.qmd"
    if os.path.exists(filename):
        subprocess.run(["quarto", "render", filename])
    
    subprocess.run(["quarto", "render", 'index.qmd'])
    
    if os.path.exists(filename):
        run_decktape(f"class{i:01d}")


if len(sys.argv) > 1:
    # Use the argument as i
    i = int(sys.argv[1])
    process_class(i)
else:
    # Run the loop
    for i in range(1, 11):
        process_class(i)