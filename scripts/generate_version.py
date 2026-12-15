
from pathlib import Path
import subprocess
import os


def get_base_version():
    version = Path("VERSION").read_text().strip()
    return version


def get_git_commit():
    result = subprocess.check_output(
        ["git", "rev-parse", "--short=7", "HEAD"],
        text=True
    ).strip()
    return result


def get_build_number():
    build_number = os.getenv("BUILD_NUMBER", "local")
    return build_number


def get_version_tag():
    base_version = get_base_version()
    commit = get_git_commit()
    build_number = get_build_number()

    version = f"{base_version}-{build_number}-{commit}"
    return version


if __name__ == "__main__":
    print(get_version_tag())

