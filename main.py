import subprocess
import sys

steps = [
    "generate_dataset.py",
    "explore_data.py",
    "preprocess.py",
    "train_model.py",
    "predict.py"
]

for script in steps:
    print(f"\nRunning {script}")
    result = subprocess.run([sys.executable, script])

    if result.returncode != 0:
        print(f"Error in {script}")
        break