import json
import os


DATA_FOLDER = "data"

os.makedirs(DATA_FOLDER, exist_ok=True)


def save_resume(data):

    with open(
        os.path.join(DATA_FOLDER, "resume.json"),
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(data, f, indent=4)


def load_resume():

    with open(
        os.path.join(DATA_FOLDER, "resume.json"),
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def save_jd(data):

    with open(
        os.path.join(DATA_FOLDER, "jd.json"),
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(data, f, indent=4)


def load_jd():

    with open(
        os.path.join(DATA_FOLDER, "jd.json"),
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)