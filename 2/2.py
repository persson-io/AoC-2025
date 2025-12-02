import logging
from typing import List

logger = logging.getLogger(__name__)


def read_input(file_path: str) -> list[str]:
    """
    Read instructions from a text file and return them as a list of strings.

    - Strips whitespace from each line.
    - Ignores empty lines.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        parts: list[str] = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            # split on commas, strip each item, ignore empty items
            for item in line.split(","):
                item = item.strip()
                if item:
                    parts.append(item)
        logger.info(f"Read {len(parts)} lines from {file_path}.")
        return parts


def parse_input(input: list) -> List[tuple[int, int]]:
    """Parse the input and return the correct output."""
    ranges = []
    for part in input:
        lo, hi = map(int, part.split("-"))
        ranges.append((lo, hi))
    logger.info(f"Parsed {len(ranges)} ranges from input.")
    logger.debug(f"Ranges: {ranges}")
    return ranges


def is_invalid_id(n: int) -> bool:
    """Check if the number is valid according to some criteria."""
    s = str(n)
    if len(s) % 2 == 1:  # odd number of digits => cannot be "block + block"
        return False
    h = len(s) // 2
    is_invalid = s[:h] == s[h:]
    if is_invalid:
        logger.debug(f"ID {n} is invalid (first half: {s[:h]}, second half: {s[h:]})")
    return is_invalid


def is_invalid_id_part_two(n: int) -> bool:
    """Check if the number is valid according to some criteria."""
    s = str(n)
    L = len(s)
    devisor = 2
    max_devisor = L
    while devisor <= max_devisor:
        if L % devisor != 0:
            devisor += 1
            continue
        block_size = L // devisor
        block = s[:block_size]
        repeats = devisor
        if block * repeats == s:
            logger.debug(f"ID {n} is invalid (block: {block}, repeats: {repeats})")
            return True
        devisor += 1
    return False


def sum_invalid_ids(ranges: List[tuple[int, int]]) -> int:
    """Sum all invalid IDs in the given ranges."""
    total = 0
    for lo, hi in ranges:
        for n in range(lo, hi + 1):
            if is_invalid_id_part_two(n):
                total += n
    logger.info(f"Total sum of invalid IDs: {total}")
    return total


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    testing = False
    if testing:
        logger.setLevel(logging.DEBUG)
        parts = read_input("2/test_input.txt")
        ranges = parse_input(parts)
        sum_invalid_ids(ranges)
    else:
        parts = read_input("2/input.txt")
        ranges = parse_input(parts)
        sum_invalid_ids(ranges)
