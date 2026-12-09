import os

HASH = 35  # ord('#')
# translate table: walls ('#') -> 1, every other byte -> 0. Lets the BFS
# treat walls as already visited, so each neighbour needs one check only.
_WALL_TABLE = bytes(1 if i == HASH else 0 for i in range(256))


def solve_one(grid, s, e, w):
    """Shortest S->E steps in a wall-padded flat grid, layer-by-layer BFS.

    grid: bytearray, '#' padding around the maze so neighbours need no
    bounds checks. s, e: flat indices. w: padded row width.
    Returns the step count, or -1 when E is unreachable.
    """
    vis = bytearray(grid.translate(_WALL_TABLE))
    vis[s] = 1
    frontier = [s]
    depth = 0
    while frontier:
        depth += 1
        nxt = []
        append = nxt.append
        for cur in frontier:
            nb = cur - w
            if not vis[nb]:
                if nb == e:
                    return depth
                vis[nb] = 1
                append(nb)
            nb = cur + w
            if not vis[nb]:
                if nb == e:
                    return depth
                vis[nb] = 1
                append(nb)
            nb = cur - 1
            if not vis[nb]:
                if nb == e:
                    return depth
                vis[nb] = 1
                append(nb)
            nb = cur + 1
            if not vis[nb]:
                if nb == e:
                    return depth
                vis[nb] = 1
                append(nb)
        frontier = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        grid = bytearray(b"#" * ((r + 2) * w))
        s = e = -1
        for row_i in range(r):
            row = toks[idx]
            idx += 1
            base = (row_i + 1) * w + 1
            grid[base:base + c] = row
            j = row.find(b"S")
            if j >= 0:
                s = base + j
            j = row.find(b"E")
            if j >= 0:
                e = base + j
        out.append(str(solve_one(grid, s, e, w)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
