import os

def solve(rows):
    # Pad with a wall border so neighbour steps need no bounds checks.
    width = len(rows[0]) + 2
    grid = bytearray(b'#' * width)
    start = goal = -1
    for row in rows:
        grid += b'#'
        base = len(grid)
        grid += row
        grid += b'#'
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e
    grid += b'#' * width
    if start < 0 or goal < 0:
        return -1
    # Bidirectional BFS, one level at a time from the smaller frontier.
    # dist arrays double as visited marks; -1 means unreached.
    size = len(grid)
    dist_f = [-1] * size
    dist_b = [-1] * size
    dist_f[start] = 0
    dist_b[goal] = 0
    front_f = [start]
    front_b = [goal]
    depth_f = depth_b = 0
    wall = 35  # '#'
    g = grid
    while front_f and front_b:
        if len(front_f) <= len(front_b):
            depth_f += 1
            nxt = []
            append = nxt.append
            for cell in front_f:
                for nb in (cell - width, cell + width, cell - 1, cell + 1):
                    if g[nb] != wall and dist_f[nb] < 0:
                        if dist_b[nb] >= 0:
                            return depth_f + dist_b[nb]
                        dist_f[nb] = depth_f
                        append(nb)
            front_f = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - width, cell + width, cell - 1, cell + 1):
                    if g[nb] != wall and dist_b[nb] < 0:
                        if dist_f[nb] >= 0:
                            return depth_b + dist_f[nb]
                        dist_b[nb] = depth_b
                        append(nb)
            front_b = nxt
    return -1

def main():
    names = [n for n in os.listdir('/input') if n.endswith('.in')]
    for name in names:
        with open('/input/' + name, 'rb') as fh:
            data = fh.read()
        answers = []
        rows = []
        for line in data.split(b'\n'):
            if line:
                rows.append(line)
            elif rows:
                answers.append(str(solve(rows)))
                rows = []
        if rows:
            answers.append(str(solve(rows)))
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + name[:-3] + '.out', 'w') as fh:
            fh.write('\n'.join(answers) + '\n')

main()
