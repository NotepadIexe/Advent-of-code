# Open the puzzle input file for reading (UTF-8)
with open("day3/text.txt", "r", encoding="utf-8") as file:
    # Read the whole file into one string
    text = file.read()
    # Split into lines: each line is one grid row
    sar = text.split("\n")

    # Collect the (row, col) coordinates of every "#" in the grid
    points = set()
    for r, row in enumerate(sar):
        for c, ch in enumerate(row):
            if ch == "#":
                points.add((r, c))

    # Counter for how many squares were found
    found = 0

    # Treat every "#" as a possible starting corner p
    for (pr, pc) in points:
        # Treat every "#" as the next corner q, so q - p is one edge of the square
        for (qr, qc) in points:
            # Edge vector from p to q
            a = qr - pr
            b = qc - pc
            # Each square has 4 edge vectors (rotations of each other).
            # Only one of them has a > 0 and b >= 0, so using just that one
            # makes sure every square is counted exactly once.
            if not (a > 0 and b >= 0):
                continue
            # The perpendicular edge: the edge vector rotated by 90 degrees
            wr, wc = -b, a
            # Third corner: q plus the perpendicular edge
            third = (qr + wr, qc + wc)
            # Fourth corner: p plus the perpendicular edge
            fourth = (pr + wr, pc + wc)
            # All four corners must be "#" (p and q already are)
            if third in points and fourth in points:
                # Report the square by its four corners and its edge vector
                print("square corners", (pr, pc), (qr, qc), third, fourth, "edge vector", (a, b))
                # Count this square
                found += 1

    # Print the total number of squares found
    print(found)