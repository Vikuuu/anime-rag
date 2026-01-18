import json
import os

# ------- CONSTANTS -------
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
)
DATASET_PATH = os.path.join(PROJECT_ROOT, "dataset")
ANIME_DATASET_PATH = os.path.join(DATASET_PATH, "anime-dataset-2023.json")


def read_file(path: str) -> dict:
    with open(path) as fp:
        data: dict = json.load(fp)
        return data
