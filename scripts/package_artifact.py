
import os
from pathlib import Path
import tarfile


def create_compressed_archive():
    version = os.getenv("APP_VERSION", "local")
    artifact_name = f"jenkins-cicd-lab-{version}.tar.gz"

    Path("dist").mkdir(exist_ok=True)

    artifact_path = Path("dist") / artifact_name

    files = [
        "app",
        "requirements.txt",
        "VERSION",
        "build_info.json"
    ]

    with tarfile.open(artifact_path, "w:gz") as archive:
        for file in files:
            archive.add(file)

    print(f"Artifact created: {artifact_path}")


if __name__ == "__main__":
    create_compressed_archive()
