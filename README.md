# Conway's Game of Life (Python)

A simple simulation of Conway's Game of Life built with **NumPy** and **Matplotlib**. A grid of cells evolves generation by generation and is animated live in a window.

<!-- Add a screenshot or GIF here, e.g.: ![demo](demo.gif) -->

## The Rules

Each cell is either alive (`1`) or dead (`0`). Every generation, each cell's next state depends on its 8 surrounding neighbours:

1. **Underpopulation:** a live cell with fewer than 2 live neighbours dies.
2. **Survival:** a live cell with 2 or 3 live neighbours stays alive.
3. **Overpopulation:** a live cell with more than 3 live neighbours dies.
4. **Reproduction:** a dead cell with exactly 3 live neighbours becomes alive.

## How It Works

- `current` holds the present generation and `next` is built separately from it, so all cells update at the same time.
- `checkneighbour(r, c)` collects the values of the 8 neighbours of a cell.
- `aliveneighbours(r, c)` counts how many of them are alive.
- `check()` loops over the grid and applies the rules to fill `next`.
- After each step, `current` is replaced by a copy of `next`, the displayed image's data is updated with `set_data`, and `plt.pause` creates the animation timing.

## Requirements

- Python 3.8+
- NumPy
- Matplotlib

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python game_of_life.py
```

A window opens and the simulation runs until you stop it (close the window or press `Ctrl+C` in the terminal).

## Configuration

| What | Where | Notes |
|---|---|---|
| Grid size | `np.zeros((40, 40), int)` | Change both arrays and the loop ranges together |
| Speed | `plt.pause(0.1)` | Smaller value means faster animation |
| Starting state | `randomlife()` or the `z` list | Random cells, or a fixed pattern |

### Try a fixed pattern

Replace the random start with a hand-picked list of `[row, column]` cells (0-indexed). For example, the **R-pentomino**, which evolves for over 1,000 generations on a large enough grid:

```python
z = [[29, 30], [29, 31], [30, 29], [30, 30], [31, 30]]
```

A **blinker** is useful for testing the rules: three cells in a row should flip between horizontal and vertical every frame.

## What You'll See

Starting from a random state, the grid usually settles into a mix of:

- **Still lifes** (blocks, beehives, loaves) that never change
- **Oscillators** (blinkers) that flip back and forth
- **Gliders** that travel across the grid

Stable shapes staying on screen is normal behaviour, not a bug.

## Known Limitations

- The outer border of the grid is treated as permanently dead (patterns do not wrap around the edges).
- Neighbour counting uses Python loops, which is simple but slower than a vectorised NumPy/`scipy` approach on large grids.
- The random start picks coordinates independently, so the same cell can be chosen twice.

## Ideas for Improvement

- Wrap-around (toroidal) edges
- Vectorised neighbour counting with `scipy.signal.convolve2d` or `np.roll`
- Click-to-toggle cells and play/pause buttons
- Generation counter in the window title
- Wrap the simulation in a `Game` class

## License

MIT. See [LICENSE](LICENSE).
