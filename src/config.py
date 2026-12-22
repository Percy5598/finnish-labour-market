
from pathlib import Path

# Find the project root regardless of the current working directory
def find_project_root():
    current = Path.cwd().resolve()

    for path in [current, *current.parents]:
        if (path / "data").is_dir() and (path / "notebooks").is_dir():
            return path

    raise FileNotFoundError(
        "Project root not found. Make sure you are running "
        "the code inside the finnish-labour-market project."
    )


PROJECT_ROOT = find_project_root()

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

DATA_PATH = RAW_DATA_DIR / "job_vacancies.csv"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
