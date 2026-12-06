"""Hexapawn positions for HER's 24 boxes, following Gardner (1962): the human moves first and only the
left-end or centre opening is used (the right end is its mirror); later positions keep mirror images."""
W, B, E = "W", "B", "."
START = ((B, B, B), (E, E, E), (W, W, W))

def moves(board, side):
    step, other = (-1, B) if side == W else (1, W)
    found = []
    for r in range(3):
        for c in range(3):
            if board[r][c] != side or not 0 <= r + step < 3:
                continue
            if board[r + step][c] == E:
                found.append((r, c, r + step, c))
            found += [(r, c, r + step, c + d) for d in (-1, 1) if 0 <= c + d < 3 and board[r + step][c + d] == other]
    return found

def play(board, move):
    grid = [list(row) for row in board]
    r, c, nr, nc = move
    grid[nr][nc], grid[r][c] = grid[r][c], E
    return tuple(tuple(row) for row in grid)

def wins(board, side):
    other = B if side == W else W
    far = 0 if side == W else 2
    return side in board[far] or not any(other in row for row in board) or not moves(board, other)

def boxes():
    found = {}
    def walk(board, side, turn):
        legal = moves(board, side)
        if side == B and legal:
            found.setdefault(board, turn)
        options = legal
        if turn == 1:  # Gardner: centre or left-end opening only
            options = [m for m in legal if m[1] <= 1]
        for m in options:
            after = play(board, m)
            if not wins(after, side):
                walk(after, B if side == W else W, turn + 1)
    walk(START, W, 1)
    return found

if __name__ == "__main__":
    found = boxes()
    from collections import Counter
    print(Counter(found.values()), len(found), "max moves", max(len(moves(b, B)) for b in found))
