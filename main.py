
import subprocess
import sys
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent

# Scripts to execute in order
SCRIPTS = [
    ("Web Scraping", "src/scraper.py"),
    ("Data Cleaning", "src/cleaning.py"),
    ("Data Analysis", "src/analysis.py"),
    ("Data Visualization", "src/visualization.py")
]


def run_project():

    print("\n====================================")
    print(" E-COMMERCE MARKETPLACE ANALYSIS")
    print("====================================")

    for step_name, script_path in SCRIPTS:

        full_path = PROJECT_DIR / script_path

        print(f"\n\nStarting: {step_name}")
        print("------------------------------------")

        if not full_path.exists():
            raise FileNotFoundError(
                f"Script not found: {full_path}"
            )

        subprocess.run(
            [sys.executable, str(full_path)],
            cwd=PROJECT_DIR,
            check=True
        )

        print(f"\n{step_name} completed successfully!")

    print("\n====================================")
    print("PROJECT EXECUTION COMPLETED!")
    print("All four stages completed successfully.")
    print("====================================")


if __name__ == "__main__":

    try:
        run_project()

    except subprocess.CalledProcessError as error:
        print("\nPROJECT FAILED!")
        print("A script returned an error.")
        print("Exit code:", error.returncode)

    except Exception as error:
        print("\nPROJECT ERROR:", error)
