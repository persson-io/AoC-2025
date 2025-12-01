import logging
from typing import Literal

logger = logging.getLogger(__name__)


def parse(instruction: str) -> tuple[Literal["L", "R"], int]:
    dir = instruction[0]
    steps = int(instruction[1:])
    return dir, steps


def read_input(file_path: str) -> list[str]:
    """
    Read instructions from a text file and return them as a list of strings.

    - Strips whitespace from each line.
    - Ignores empty lines.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f]
    return [line for line in lines if line]


def rotate(dir: Literal["L", "R"], steps: int, pos: int = 50) -> int:
    if dir == "L":
        pos = (pos - steps) % 100
    else:
        pos = (pos + steps) % 100
    return pos


def times_passing_zero(dir: Literal["L", "R"], steps: int, pos: int = 50) -> int:
    count = 0
    if dir == "L":
        for _ in range(steps):
            pos = (pos - 1) % 100
            if pos == 0:
                count += 1
    else:
        for _ in range(steps):
            pos = (pos + 1) % 100
            if pos == 0:
                count += 1
    return count


def count_times_at_zero(instructions: list[str]) -> int:
    pos = 50
    count = 0
    logger.info(f"The dial starts by pointing at {pos}.")
    for instruction in instructions:
        dir, steps = parse(instruction)
        old_pos = pos
        pos = rotate(dir, steps, old_pos)
        count += times_passing_zero(dir, steps, old_pos)
        logger.debug(f"The dial is rotated {dir}{steps} to point at {pos}.")
        # if pos == 0:
        #    count += 1
    return count


if __name__ == "__main__":
    test = False
    if test:
        logging.basicConfig(level=logging.DEBUG)
        count = times_passing_zero("R", 1000, 50)
        logger.info(f"The dial pointed at 0 a total of {count} times.")
        instructions = read_input("1/test_input.txt")
    else:
        logging.basicConfig(level=logging.INFO)
        instructions = read_input("1/input.txt")
    times_at_zero = count_times_at_zero(instructions)
    logger.info(f"The dial pointed at 0 a total of {times_at_zero} times.")
