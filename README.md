# Sudoko-solver---CSP
A Python implementation of a Sudoku solver - a Constraint Satisfaction Problem, solved using backtracking search.

- **Variables** — each of the 81 cells on the 9x9 grid.
- **Domains** — every empty cell can take a value from `{1, ..., 9}`; filled cells have a domain of just their given value.
- **Constraints** — all-different constraints across three units for every cell:
  - its row
  - its column
  - its 3x3 box
 
## Algorithm
 
it uses  **backtracking search**:
 
1. **Find an empty cell.** If none exists, the board is solved.
2. **Try a candidate value** (1–9) for that cell.
3. **Check constraints** — verify the value doesn't already appear in the same row, column, or box (`is_valid`).
4. **Assign and recurse** — if valid, place the value and recursively try to solve the rest of the board.
5. **Backtrack on failure** — if the recursive call can't complete the puzzle, undo the assignment and try the next candidate value. If all 9 values fail for a cell, the algorithm backtracks further up the recursion.

run
```bash
python sudoku_solver.py
```


<img width="522" height="316" alt="image" src="https://github.com/user-attachments/assets/cec7100f-c4ae-457a-988f-7d979b571ed6" />
