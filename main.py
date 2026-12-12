"""64-Maze Blitz: shortest path in grid mazes.

Reads /input/<id>.in (a batch of mazes) and writes /output/<id>.out with one
line per maze: the minimum number of 4-directional steps from 'S' to 'E',
or -1 when 'E' is unreachable.
"""
import os
import sys


def solve_maze(rows, cols, lines):
    """Return the shortest S->E distance by BFS over a flat padded grid."""
    width = cols + 2
    open_cell = bytearray((rows + 2) * width)
    start = exit_ = -1
    for r in range(rows):
        base = (r + 1) * width + 1
        line = lines[r]
        for c in range(cols):
            ch = line[c]
            if ch != 35:  # '#'
                open_cell[base + c] = 1
                if ch == 83:  # 'S'
                    start = base + c
                elif ch == 69:  # 'E'
                    exit_ = base + c
    if start < 0 or exit_ < 0:
        return -1
    if start == exit_:
        return 0
    # Bidirectional BFS: grow the smaller frontier, and stop as soon as the
    # two searches touch, which halves the explored area on open grids and
    # long corridors.
    seen_a = bytearray(len(open_cell))
    seen_b = bytearray(len(open_cell))
    seen_a[start] = 1
    seen_b[exit_] = 1
    front_a = [start]
    front_b = [exit_]
    depth_a = 0
    depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            for v in front_a:
                for nb in (v - 1, v + 1, v - width, v + width):
                    if open_cell[nb] and not seen_a[nb]:
                        if seen_b[nb]:
                            return depth_a + depth_b + 1
                        seen_a[nb] = 1
                        append(nb)
            front_a = nxt
            depth_a += 1
        else:
            nxt = []
            append = nxt.append
            for v in front_b:
                for nb in (v - 1, v + 1, v - width, v + width):
                    if open_cell[nb] and not seen_b[nb]:
                        if seen_a[nb]:
                            return depth_a + depth_b + 1
                        seen_b[nb] = 1
                        append(nb)
            front_b = nxt
            depth_b += 1
    return -1


def main():
    in_dir = os.environ.get("MAZE_IN", "/input")
    out_dir = os.environ.get("MAZE_OUT", "/output")
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        case = name[:-3]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read().splitlines()
        pos = 0
        t = int(data[pos])
        pos += 1
        answers = []
        for _ in range(t):
            rows, cols = (int(x) for x in data[pos].split())
            pos += 1
            answers.append(str(solve_maze(rows, cols, data[pos:pos + rows])))
            pos += rows
        with open(os.path.join(out_dir, case + ".out"), "w") as fh:
            fh.write("\n".join(answers))
            fh.write("\n")


if __name__ == "__main__":
    main()
