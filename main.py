import argparse
import pathlib
import xml
from loguru import logger

def parse_args():
    parser = argparse.ArgumentParser(description="Burp TUI Viewer")
    parser.add_argument(
        "-f",
        "--file",
        type=pathlib.Path,
        required=True,
        help="Path to the Burp Suite http export file",
    )
    return parser.parse_args()

def main():
    # NOTE - Getting the arguments
    args = parse_args()

    # TODO - Check if file exist
    # TODO - Check if file is usable (readable + ?)

    # TODO - Init the Terminal UI


    pass

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.exception("An error occurred: {}", e)
        raise e
else:
    logger.critical("This script should not be used as an independant script, and not a module. Exiting...")
    exit(1)