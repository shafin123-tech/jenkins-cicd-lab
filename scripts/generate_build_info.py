
import os
import json
from datetime import datetime, timezone

from generate_version import get_git_commit, get_build_number


def get_version():
    version = os.getenv("APP_VERSION", "local")
    return version


def get_job_name():
    job_name = os.getenv("JOB_NAME", "local")
    return job_name

def write_build_info():
    timestamp = datetime.now(timezone.utc).isoformat()

    build_info = {
        "application": "jenkins-cicd-lab",
        "version": get_version(),
        "build_number": get_build_number(),
        "git_commit": get_git_commit(),
        "job_name": get_job_name(),
        "build_timestamp": timestamp
    }

    with open("build_info.json", "w") as file:
        json.dump(build_info, file, indent=4)


if __name__ == "__main__":
    write_build_info()