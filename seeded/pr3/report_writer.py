"""Write plain text reports."""


def write_report(path: str, lines) -> int:
    """Write the lines to path, one per row. Return the number of rows."""
    fh = open(path, "w", encoding="utf-8")
    count = 0
    for line in lines:
        fh.write(line.rstrip() + "\n")
        count += 1
    fh.close()
    return count


def read_report(path: str) -> list:
    with open(path, encoding="utf-8") as fh:
        return [row.rstrip("\n") for row in fh]