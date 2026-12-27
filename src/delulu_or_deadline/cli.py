"""Command-line entry point for Delulu or Deadline."""

import argparse
import sys

from .extraction import extract_tasks




def main() -> None:
    parser = argparse.ArgumentParser(
        prog="delulu",
        description="Delulu or Deadline — capture a brain dump for task extraction.",
    )
    parser.add_argument("dump", help="Quoted text, or - to read from stdin")
    args = parser.parse_args()
    brain_dump = sys.stdin.read() if args.dump == "-" else args.dump

    if not brain_dump.strip():
        parser.error("dawg , give some goal !!!")

    result = extract_tasks(brain_dump)

    if not result.tasks:
        print("all delulu bish ? no deadlines huh!")

    
    for index, task in enumerate(result.tasks , start=1):

        print(f"{index}. {task.title}")
        print(f"    Deadline: {task.deadline} ")

     


if __name__ == "__main__":
    main()
