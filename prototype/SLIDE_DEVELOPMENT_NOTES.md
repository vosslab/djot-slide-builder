# Slide development notes

## Three BPQ biochemistry trials

Build [the nine-slide review master](bpq_biochemistry.djot). These are trial activities for
buffers, enzyme kinetics and regulation. Each vote uses the built-in question and answer
reveal. The paired `.bbq.txt` file beside each subdeck is the current instructor record.
The original samples in `assets/bpq/source/` are baselines for the checks below.

### Replace one activity

Use [the refresh workflow](../docs/slide-specs/BPQ_PROBLEMS.md#refresh-an-existing-vote).
For example, to draw a new kinetics problem from the repository root:

```bash
source source_me.sh
mkdir -p _temp
out=$(mktemp -d "$PWD/_temp/kinetics-XXXXXXXX")
(
  cd ~/nsh/PROBLEMS/biology-problems && source source_me.sh &&
  generator="$PWD/problems/biochemistry-problems/enzymes/michaelis_menten_table-Km.py" &&
  cd "$out" && python3 "$generator" -d 1
)
python3 deck_tools.py bpq-refresh prototype/bpq/half_maximum.djot "$out"/bbq-*.txt
```

Repeat the last command with `--write` to install that exact draw. All three generators
below are under BPQ's `problems/biochemistry-problems/` (Neil R. Voss, CC BY 4.0).
Keep the question family aligned with the teaching slides.

### Findings by activity

- [Buffer ratio](bpq/buffer_ratio.djot), `buffers/Henderson-Hasselbalch.py`, equation
  mode. Use several rows for distinct formulas. The original 1fd6_e110 has answer A.
  The text helper now linearizes simple MathML fractions. A second draw (1fd6_5011)
  switched to a minus sign and the reciprocal ratio. Check both by setting base to
  ten times acid. The correct expression puts pH one unit above pKa.
- [Half maximum](bpq/half_maximum.djot), `enzymes/michaelis_menten_table-Km.py`.
  The styled data table now fills two editable panels. Original c403_8028 has 15 rows,
  a plateau near 140 and answer C, 0.020 mM at 70. The generator rounds velocities
  upward to tenths. Replacement c9d5_a81c has 12 rows and answer B, 0.002 mM at 60.
- [Feedback](bpq/feedback.djot), `enzymes/feedback_splitting_pathway.py -p C`.
  Choose a high-product question, since part C also generates mutations. The
  [drawing](assets/bpq/feedback/pathway.drawn.svg) is captured once and appears on
  all three slides. Original 7866_84fb has answer C, Y inhibits E6 and S builds up.
  Replacement f19e_3551 has answer A, K inhibits E7 and D builds up. State the
  assumptions on the full-width diagram before asking for a prediction.

## Chromosome review

The [review deck](chromosome_review.djot) and [four-figure mini deck](chromosome_engine_mini.djot)
share the [chromosome source records](chromosome_review_sources.md). Those records link the
original slide inventory, replacement recipes, review feedback, and the evidence behind C18.

## Glycolysis motion trial

The [eight-slide trial](glycolysis_motion.djot) explores steps 4, 5, 9 and 10 from
[BIOL 301 lecture 11C](../biol301/LECT11/djot/lect11c-glycolysis.djot). The lecture stays
unchanged. The two opening stills let students predict the split and find the carbonyl
before the loop runs on slide 3. Slide 4 connects two GAP molecules to ATP yield.

The [reaction script](assets/glycolysis_motion/glycolysis.json) uses Ferrum 26.12 V2.
The [starting drawing](assets/glycolysis_motion/fructose-1-6-bisphosphate.cdml) uses
the heavy-atom layout from the course helper with `direction=(6, 3)`, enlarged uniformly.
The CDML names the six carbons in substrate order and gives the hydrogens separate
positions and identities. The [product drawing](assets/glycolysis_motion/two-gap.cdml)
keeps those identities. Ferrum draws all frames and highlights.

| Time | Reading the drawing |
| --- | --- |
| 0 to 3.2 s | Gold marks carbons 1 through 3 and teal marks 4 through 6. Red marks the bond between the two groups. |
| 3.2 to 5 s | Aldolase splits the chain. Each product keeps one phosphate. |
| 5 to 8 s | The left sugar (DHAP) has a middle C=O. The right sugar (GAP) has a terminal C=O. |
| 8 to 10 s | Triose phosphate isomerase converts DHAP to GAP. The left C=O is now at the end. |
| 10 to 15 s | Turning the right GAP by 180 degrees brings both structures into the same orientation. No bonds change during the turn. |

Ferrum's planar reaction profile omits stereochemistry. The drawing tracks connectivity
and net changes. The moving hydrogen accounts for the atoms, without depicting enzyme
intermediates or a measured proton path. Continuous interpolation for step 5 brought a
hydrogen too close to a carbon label. Ferrum refused the short transition bond. The
`instant` endpoint change keeps both states readable. Explicit terminal hydrogens let
the right product rotate without a condensed CH2 label colliding with its bonds.

The [lecture catalog](../biol301/LECT11/chemistry/respiration.yaml) supplies
`open-fructose-1-6-bisphosphate`, `dihydroxyacetone-phosphate` and
`glyceraldehyde-3-phosphate`. RDKit comparisons of Ferrum's inspected frames at 0,
6500, 8500 and 13000 ms matched the corresponding planar graphs. All 30 atom identities
and the total charge of -4 persisted. The WebP and embedded GIF both decoded as
15-second loops. Live presentation playback remains unverified.

### Phosphate transfer

Slides 5 through 8 follow the same phosphorus through two reactions. The
[second script](assets/glycolysis_motion/payoff.json) combines the
[starting structures](assets/glycolysis_motion/2pg-adp.cdml) and
[products](assets/glycolysis_motion/products.cdml) in one 16-second loop.

- In step 9, blue marks the atoms of water. Gold stays on the phosphorus in
  2-phosphoglycerate and then PEP. ADP and the proton wait for step 10.
- At 8.6 seconds, teal marks the two phosphorus atoms in ADP and the oxygen that
  will link to the incoming phosphate. The gold phosphorus becomes the third
  phosphorus in ATP. The oxygen that connected it to the carbon chain stays on
  carbon 2 and forms the carbonyl in pyruvate.

Ferrum placed the heavy atoms using the [respiration catalog](../biol301/LECT11/chemistry/respiration.yaml)
and the [ATP entry](../biol301/LECT03/chemistry/carbon.yaml). Removing the terminal
phosphoryl group from ATP and giving the newly terminal oxygen a negative charge
provided the ADP input. The planar drawings preserve the single and double bonds of
adenine. Hydrogen positions and the water path are authored reaction inputs. The
animation illustrates net changes and omits enzyme intermediates and stereochemistry.

At 0, 7.2 and 13.7 seconds the inspected graphs matched the expected reactants,
PEP and water, and final products. All 41 mapped atoms persisted with a total charge
of -5. The 20 fps WebP leaves time to inspect PEP after water departs and fits the
builder's decoded GIF budget at full resolution.

### Regenerate the trial

From the slide repository root, use a fresh review directory for each run. Ferrum
requires new output paths. The SVG stills remain separate from the two WebPs.

```bash
ferrum="${FERRUM_ROOT:-$HOME/nsh/RUST/ferrum-chemical-forge}/build/bin/ferrum"
src=prototype/assets/glycolysis_motion
mkdir -p _temp
out=$(mktemp -d _temp/glycolysis.XXXXXX)
"$ferrum" reaction validate "$src/glycolysis.json"
"$ferrum" reaction inspect "$src/glycolysis.json"
"$ferrum" reaction render "$src/glycolysis.json" --at-ms 0 -o "$out/fructose.drawn.svg"
"$ferrum" reaction render "$src/glycolysis.json" --at-ms 6500 -o "$out/split.drawn.svg"
"$ferrum" reaction render "$src/glycolysis.json" --at-ms 13000 -o "$out/two-gap.drawn.svg"
"$ferrum" reaction animate "$src/glycolysis.json" -o "$out/glycolysis.animated.webp"
"$ferrum" reaction validate "$src/payoff.json"
"$ferrum" reaction inspect "$src/payoff.json"
"$ferrum" reaction render "$src/payoff.json" --at-ms 0 -o "$out/2pg-adp.drawn.svg"
"$ferrum" reaction render "$src/payoff.json" --at-ms 7300 -o "$out/pep-water.drawn.svg"
"$ferrum" reaction render "$src/payoff.json" --at-ms 13800 -o "$out/atp-pyruvate.drawn.svg"
"$ferrum" reaction animate "$src/payoff.json" -o "$out/payoff.animated.webp"
```

After checking both reactions and their final frames, copy the outputs into `$src`.
Build with `source source_me.sh && python3 deck_tools.py build -f odp prototype/glycolysis_motion.djot`.
The [GIF fallback](../docs/slide-specs/RASTER_IMAGE_GUIDE.md#animated-images) comes from
the sibling WebP at build time.

## Biochemical reaction motion trial

The four-slide [trial deck](biochem_reaction_motion.djot) pairs still images with animated
versions for hemiacetal formation (08B/57) and the enolase reaction (05B/39). Each pair
keeps its teaching question while showing the net bond and atom changes. The animations run for
9 seconds and use lightning-bolt bursts to code overall heat exchange in each stated example.
The cue is separate from &Delta;G and individual bond changes. Reaction references and scope notes
are in the [biochemistry image tools guide](../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md).
The guide notes that the bursts do not depict electricity or electron transfer. GIF references are
converted from the paired WebPs during deck build. Moving pages play in the ODP. The PDF shows
the first frame.

For offline review, open the HTML trial at `output/biochem_reaction_motion.html`; its controls switch among Original, Highlights, and Animation. The static PDF shows the full highlights on slides 1 and 3 and the original first frames on slides 2 and 4. Keep both lab trials separate from live lectures. For figure review, follow the [image replacement checklist](../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) and [slide conversion checklist](../docs/SLIDE_CONVERSION_CHECKLIST.md).
