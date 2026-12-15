import hashlib

import argparse
from pathlib import Path


def calculate_checksum(file_path):
    hash_object = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            hash_object.update(chunk)

    checksum = hash_object.hexdigest()
    return checksum


# file_path = "dist/jenkins-cicd-lab-1.0.0-10-dfe23de.tar.gz"



def write_checksum(file_path, checksum):
    checksum_path = f"{file_path}.sha256"

    filename = Path(file_path).name

    with open(checksum_path, "w") as file:
        file.write(f"{checksum}  {filename}\n")



def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--file", required=True)

    args = parser.parse_args()

    checksum = calculate_checksum(args.file)

    write_checksum(args.file, checksum)

    print(checksum)


if __name__ == "__main__":
    main()



