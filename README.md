# Twelve black squares suffice for Langton's ant to avoid the highway

Published on Hexagon · [hexagon:2612.06991v1](https://hexagonmath.org/2612.06991v1)

**Peiyuan Cai** · [Three-page note](paper/twelve-ams.pdf) · [Starting coordinates](seed.json) · [Lean proof](lean/Counterexample.lean)

After 17,393 steps the ant reaches (33, 4) facing east and begins an expanding spiral.
Each pair of laps takes 512 more steps than the previous pair. We prove that the
sequence of turns has no eventual period, so the ant never settles into the
standard 104-step highway. This gives an upper bound of **12** on the minimum
number of initially black squares.

![Twelve starting squares and two stages of the expanding spiral](paper/configuration.png)

*From left to right, the board after 0, 17,393 and 52,289 steps. The red dot marks the ant. The scales differ.*

## Start the ant

In [seed.json](seed.json), `pos` is the origin and `heading` is 0 (north).
The positive axes point east and north. Only the squares in `black` start black.
Turn right on white or left on black, flip the square, then move one step.
The field `steps` counts moves to the start of the first double lap.

## Check the result

Run either command from the repository root with Python 3.9 or later.

```sh
python3 check_note.py
```

This repeats the finite calculations in the note using only the Python standard
library. It reconstructs the first double lap, checks the fold for all 2,264
labels and verifies that the discrepancies miss the squares the ant reads.
The induction is on page 3.

```sh
python3 lean/verify.py
```

With Lean 4.33.0 and its `leanchecker` on your path, this compiles the proof
in a temporary directory, checks the axiom report and replays the proof with
`leanchecker --fresh`. The main results are `Langton.cells_count`,
`Langton.never_periodic` and `Langton.no_highway`. Only Lean's core library is needed.

To rebuild the note, run `pdflatex main.tex` twice in [paper](paper/).

## How we got from fourteen to twelve

We replaced the three black squares (0, −13), (1, −13) and (2, −9) with
one at (2, −11). Compare the first 6,860 steps of the old walk with the
first 6,896 of the new one. Both walks enter the rectangle
−14 ≤ x ≤ 14, −33 ≤ y ≤ −4 exactly 83 times. The entry positions and
headings agree in order.
All 4,806 steps outside it agree. The extra 36 steps are spent inside.

## Earlier work

We adapted the double laps and Lean proof from
[offroad-ant's 97-square construction](https://github.com/gtjmpaamgdgtpdj/langton-ant-97/tree/f02fb32c62cf7a0e931552ffb3171c3bc4741d56)
to different corners and joins. The [upstream MIT license](lean/LICENSE-upstream)
is included. For the original spiral, see [Gundersen's note](https://hexagonmath.org/2612.04270v1).

Our earlier [116-square construction and search history](https://github.com/Peiyuan-Cai/langton-ant-spiral/tree/d658d4b2f5743271069ada8a3cf4618b59ef85aa)
remain available at the linked commit.

**AI use.** We set the research direction and wrote the manuscript with OpenAI Codex,
which wrote the code and adapted the Lean proof under our guidance.

## Citation

Peiyuan Cai (2026). *Twelve black squares suffice for Langton's ant to avoid the highway*.
[Hexagon preprint 2612.06991v1](https://hexagonmath.org/2612.06991v1).

If you use the code, please also cite the exact commit you used.
See [CITATION.cff](CITATION.cff) for the citation metadata.

## License

- **Code.** The Python scripts and Lean proof are licensed under the
  [MIT License](LICENSE). The adapted Lean proof retains
  [offroad-ant’s original MIT notice](lean/LICENSE-upstream).
- **Paper and documentation.** The paper, LaTeX source, figures and README
  are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  This also covers [seed.json](seed.json) to the extent that copyright or
  similar rights apply. See the [full license](paper/LICENSE).

When reusing material under CC BY 4.0, credit Peiyuan Cai, link to the
[original paper](https://hexagonmath.org/2612.06991v1) and the
[license](https://creativecommons.org/licenses/by/4.0/), and indicate any changes.
