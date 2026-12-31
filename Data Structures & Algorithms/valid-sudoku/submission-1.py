from collections import defaultdict


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # seen = set()

        # # 1. Check rows
        # for r in range(9):
        #     seen.clear()
        #     for c in range(9):
        #         val = board[r][c]
        #         if val != '.':
        #             if val in seen:
        #                 return False
        #             seen.add(val)

        # # 2. Check columns
        # for c in range(9):
        #     seen.clear()
        #     for r in range(9):
        #         val = board[r][c]
        #         if val != '.':
        #             if val in seen:
        #                 return False
        #             seen.add(val)

        # # 3. Check 3x3 boxes
        # for box_r in range(0, 9, 3):
        #     for box_c in range(0, 9, 3):
        #         seen.clear()
        #         for r in range(box_r, box_r + 3):
        #             for c in range(box_c, box_c + 3):
        #                 val = board[r][c]
        #                 if val != '.':
        #                     if val in seen:
        #                         return False
        #                     seen.add(val)

        # return True

        ## defaultdict: dictionary of sets
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue

                if val in rows[r] or val in cols[c] or val in boxes[(r // 3, c // 3)]:
                    return False

                rows[r].add(val)
                cols[c].add(val)
                boxes[(r // 3, c // 3)].add(val)

        return True
