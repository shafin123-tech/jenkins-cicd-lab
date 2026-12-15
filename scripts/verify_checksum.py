
import argparse
import sys

from generate_checksum import calculate_checksum


def verify_checksum(file_path):
    checksum_path = f"{file_path}.sha256"

    with open(checksum_path, "r") as file:
        content = file.read().strip()

    expected_checksum = content.split()[0]

    actual_checksum = calculate_checksum(file_path)

    if actual_checksum == expected_checksum:
        return True
    else:
        return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)

    args = parser.parse_args()

    try:
        result = verify_checksum(args.file)

        if result:
            print("Checksum verification passed")
            sys.exit(0)
        else:
            print("Checksum verification failed")
            sys.exit(1)

    except (OSError, IndexError) as error:
        print(f"Verification error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
