# Generation ID: Hutch_1764572936477_0k9iwht74 (前半)

def myai(board, color):
    """
    オセロで最も多くの石が取れる位置を返す
    """
    size = len(board)
    opposite_color = 3 - color
    max_flips = -1
    best_move = None

    for row in range(size):
        for col in range(size):
            if board[row][col] == 0:
                flips = count_flips(board, row, col, color, opposite_color, size)
                if flips > max_flips:
                    max_flips = flips
                    best_move = (col, row)

    return best_move if best_move else (0, 0)


def count_flips(board, row, col, color, opposite_color, size):
    """
    指定位置に置いた場合に取れる石の数を計算
    """
    total_flips = 0
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    for dr, dc in directions:
        flips = 0
        r, c = row + dr, col + dc

        while 0 <= r < size and 0 <= c < size and board[r][c] == opposite_color:
            flips += 1
            r += dr
            c += dc

        if 0 <= r < size and 0 <= c < size and board[r][c] == color and flips > 0:
            total_flips += flips

    return total_flips

# Generation ID: Hutch_1764572936477_0k9iwht74 (後半)
