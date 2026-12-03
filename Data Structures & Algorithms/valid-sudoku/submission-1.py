class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = set()
            for elem in row:
                if elem == '.':
                    continue
                if elem in seen:
                    return False
                seen.add(elem)

        # check columns
        for c in range(9):
            seen = set()
            for r in range(9):
                elem = board[r][c]
                if elem == '.':
                    continue
                if elem in seen:
                    return False
                seen.add(elem)

        # check 3x3 boxes
        boxes = {}
        for r in range(9):
           
            for c in range(9):
                elem = board[r][c]
                if elem == '.':
                    continue
                key = (r // 3, c // 3)
                if key not in boxes:
                    boxes[key] = set()
                if elem in boxes[key]:
                    return False
                boxes[key].add(elem)
                
        return True