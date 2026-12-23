# Djot slide content

Use this reference for content inside a slide. See [DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md)
for deck structure, includes, layouts, slots, citations, and speaker notes.

## Teaching content

Component images are whole paragraphs with meaningful alt text and a repository-relative path.
The compiler fits them with preserved proportions.
Use the [image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when selecting or replacing
component artwork.

```djot
![Replication fork diagram](assets/replication-fork.png)
```

Use ordinary Djot paragraphs, unordered or ordered nested lists, strong emphasis, emphasis, and
links. Use a pipe table when its rows and cells carry the instructional structure. A body or panel
may contain one table alongside headings, prose, lists, and component images in source order.
Use separate slots for multiple tables. Start with
[TABLE_AUTHORING_GUIDE.md](TABLE_AUTHORING_GUIDE.md) for preset selection and teaching recipes.

```djot
| Enzyme | Role |
| --- | --- |
| Helicase | Opens the duplex |
| Ligase | Seals a nick |
```

### Cell formatting and spans

Declare a shared preset immediately before each table. Use `{table-style=standard}` for ordinary
tables and start with the preset's defaults. See [TABLE_AUTHORING_GUIDE.md](TABLE_AUTHORING_GUIDE.md)
for the default-first authoring policy. The shared presets are `standard`, `comparison`,
`working`, `testcross`, `punnett`, `matrix-lower`, and `matrix-upper`.
Formatting precedence is theme defaults, preset/region rules, table attributes, then cell
attributes. Region rules apply in this order: numeric, row header, header, total, matrix diagonal,
unused matrix triangle. Numeric alignment recognizes plain numeric content; total rows recognize
`Total`, `Totals`, and `Grand total`. Punnett and matrix presets mark first-column row headings.

Matrix presets require a header, distinct nonempty axis labels, no spans, and corresponding row
and column labels at every overlapping position. Cropped axes must have one consistent relative
offset. Ambiguous axes produce an error; use `standard` with explicit cell borders instead.
Presets format existing values without deleting cells or inferring scientific identity.

Use the CSS property name `background-color` in Djot attribute syntax to fill one entire
native table cell. Wrap all of the cell's content, including nested formatting:

```djot
| Gene | Count | Class |
| --- | --- | --- |
| [c]{background-color=#F6E8FB} | [*167*]{background-color=#F6E8FB} | [R]{background-color=#F6E8FB} |
| []{background-color=#E6E6E6} | 469 | P |
```

An empty attributed span produces an empty shaded cell, useful for covering a gene column.
The value must be a six-digit `#RRGGBB` color. This is a cell attribute, not a text highlight;
partial-cell spans and uses outside tables are rejected. It may share the outer wrapper with
`color` or `underline=true`; ordinary formatting, links, and math remain inside the cell.
This uses CSS property naming, not an arbitrary CSS `style` declaration.

The explicit fill overrides normal header, body, and total fills. It does not change text color,
padding, or alignment. Omit it to retain the existing theme fill. Use pale surfaces
with readable text and retain explicit labels alongside color. The ODP contains real editable
cell backgrounds, not overlay shapes or rasterized tables.

Use CSS-named `text-align=left`, `center`, or `right` in the same whole-cell wrapper.
Table headers default to centered black text on a light course-colored fill; all cells default
to middle vertical alignment. The `standard` preset uses 9 pt horizontal and 4 pt vertical padding.

Numeric auto-alignment is selected for whole body columns whose nonempty, unmerged cells are all
recognized numbers. Mixed columns keep the preset's ordinary alignment. Headers and merged cells
do not classify columns; merged cells keep preset alignment. Equations and `?` are nonnumeric.
Entirely empty columns keep preset alignment. Matrix styles retain their cell-based numeric rules.

Explicit alignment overrides header centering and numeric auto-alignment; it does not change column widths.
For example, `[R]{background-color=#D38CED text-align=center}` centers a classification label.

Formatting properties may appear immediately before the table to set its defaults, or on a
whole-cell wrapper to override one cell:

| Property | Accepted value |
| --- | --- |
| `background-color` | Six-digit `#RRGGBB` |
| `text-align` | `left`, `center`, `right` |
| `vertical-align` | `top`, `middle`, `bottom` |
| `font-size` | Finite point value of at least `1pt`, such as `36pt` |
| `border`, `border-top`, `border-right`, `border-bottom`, `border-left` | `none` or `Npt solid\|dashed\|dotted COLOR` |
| `padding` | One to four nonnegative finite point values |
| `padding-top`, `padding-right`, `padding-bottom`, `padding-left` | One nonnegative finite point value |

Border widths must be positive; use `none` for an absent border. `COLOR` is a six-digit hex color
or an existing text color role such as `accent`. Quote multiword values. Padding shorthand uses
CSS order: one value for all sides; two for vertical/horizontal; three for top/horizontal/bottom;
four for top/right/bottom/left. Side-specific properties win over the shorthand regardless of
attribute order. Unsupported properties, expressions, units, and duplicate attributes fail
validation. These attributes do not accept arbitrary CSS `style` declarations.

```djot
{table-style=working padding="6pt 10pt" border=none}
| Step | Explanation |
| --- | --- |
| [Define H~0~]{vertical-align=top border-left="2pt solid accent" padding-left=12pt} | State the expected relationship before inspecting the outcome. |
```

Each shared native edge has one resolved border. The stronger explicit scope wins; within the
same scope, greater width wins. Equal-width ties use the lower or right candidate. A merged cell's entire side uses one
uniform border across all touching neighbors. Specify compatible boundaries around merges.

Use HTML-named `colspan` to merge adjacent columns. Supply one positive integer and omit the
source cells covered by the merge; each row must still occupy the same logical column count.
The native ODP stores the merge and its covered grid positions:

```djot
{column-widths="1,1,1,2,1.5"}
| C | D | H | Count | Class |
| --- | --- | --- | --- | --- |
| [c]{text-align=center} | d | h | 1 | R |
| [Total]{colspan=3 background-color=#BDD0E4} | 1,400 | |
```

The first three equal weights keep gene columns equal; the total spans their combined width.
Spans work with automatic widths, `table-group`, or explicit proportions. Row spans are not an
authored feature. Backgrounds and alignment may be combined with `colspan` and inline styles.

For tables repeated across question/answer slides, give each table the same semantic group:

```djot
{table-group="overlap-cross"}
| | A3 | A4 |
| --- | --- | --- |
| A1 | ? | ? |
| A2 | ? | ? |
```

The compiler measures all tables in that group before laying out any slide, including later
answers and hidden slides. It pools column needs at the theme's normal body size, then uses
those shared needs when fitting each table. Tables with the same available width receive the
same column widths even if their text sizes differ. Editing an answer updates the whole group.
Groups are scoped to one deck and require the same number of columns; row heights still follow
each table's content. Group names start with a letter and contain letters, digits, `_`, or `-`.
Unrelated tables remain independent. Do not combine `table-group` with `column-widths`.

For deliberate manual proportions, set `column-widths` immediately before a table instead.
Weights apply to the full column widths, including padding:

```djot
{column-widths="1,3,3"}
| | A3 | A4 |
| --- | --- | --- |
| A1 | ? | ? |
| A2 | ? | ? |
```

Supply one positive finite numeric weight per column. Here the label column receives one
seventh of the width and each outcome column receives three sevenths. Omit the attribute for
automatic content-based widths. The table remains editable; wrapping and row heights still
respond to its content. Invalid, duplicate, or non-table uses are rejected.

## Text formatting

Use `{color=<name>}` immediately before a paragraph, list, list item, arrow, or outline to color the
whole object. Use a Djot attributed span for a shorter colored run:

```djot
{color=red}
This whole warning is red.

Each child inherits one [red haplotype]{color=red} and one
[green haplotype]{color=green} in this example.
```

The closed names are `accent`, `black`, `red`, `orange`, `green`, `blue`, `purple`, and `gray`.
`accent` follows the deck's course theme. The remaining names resolve to repository colors rather
than arbitrary hexadecimal values. Inline spans additionally accept six-digit RGB values, such as
`[source emphasis]{color=#CC00CC}`, to retain imported colors that have no semantic alias. These
colors still need visual review for contrast and meaning. Duplicate colors, malformed RGB values,
unknown names, and unsupported attribute scopes are source errors.

The standard inline formatting forms are supported as editable slide text:

| Markup | Appearance |
| --- | --- |
| `_italic_` or `{_italic_}` | Italic |
| `*bold*` or `{*bold*}` | Bold |
| `` `code` `` | Monospace verbatim text |
| `H~2~O` | Subscript 2 |
| `20^th^` | Superscript th |
| `{=highlighted=}` | Pale yellow highlight |
| `{+insert+}` | Underline |
| `{-delete-}` | Strikethrough |

For example, `- Next week: {=Shark Talk presentations=}` highlights only the presentation name.
Formatting can nest, such as `{=*bold highlight*=}`. Subscript and superscript also accept
braced delimiters (`{~2~}`, `{^th^}`); they retain ordinary editable characters rather than
substituting Unicode glyphs. Insert/delete render as visual formatting, not tracked revisions.
See the [Djot syntax reference](https://github.com/jgm/djot/blob/main/doc/syntax.md).

Preserve emphasis with `*bold*`, `_italic_`, `*_bold italic_*`, and
`[*underlined bold*]{underline=true}`. Color and underline can coexist on the same span. Literal
ALL CAPS remains unchanged; import also applies explicit source uppercase/lowercase transformations.

For numbered allele subscripts, use numeric character references: `A&#x2082;` renders as
A with subscript 2, and `A&#x2081;A&#x2082;` renders both allele indices below the baseline.
These remain editable text and work inside colored spans and table cells.
Generation labels use the same convention: `F&#x2081;` and `P&#x2082;`.
For raised allele letters, use numeric references to modifier letters, such as
`I&#x1D2C;` (I with superscript A), `I&#x1D2E;` (I with superscript B),
and `C&#x1D3F;` (C with superscript R). Preserve the source allele letter case.

Use backticks for a short fixed-width sequence in Atkinson Hyperlegible Mono. Ordinary text uses
Atkinson Hyperlegible Next; literal URLs use IBM Plex Sans Condensed. Font-family choices and
missing-glyph substitutions belong to the backend, not Djot attributes.
Fenced code preserves aligned multiline Djot
source and currently receives a native-destination diagnostic before rendering.

~~~~djot
The template is `ATGC`.

```text
5'-ATGC-3'
3'-TACG-5'
```
~~~~

The inner fence in the example represents source; choose a longer outer fence when copying it into
a Djot document.

### Links

Bare `http://` and `https://` URLs become editable native hyperlinks automatically. Show the
complete web address on student slides with descriptive text beside it. Use explicit Markdown
link syntax if the displayed address and its click destination differ.
The scheme colon does not need escaping. Imported spellings such as `https\://example.com`
also become hyperlinks, with the backslash removed from the destination.

### Automatic runt handling

The renderer automatically rebalances a short final line by moving words from the preceding line.
It preserves wording, inline styles, font size, paragraph/list structure, and line count. It emits
editable soft line breaks in the ODP only when a correction is possible. This needs no Djot markup.

The correction uses the audit's existing runt rule: a single-word final line or a final line less
than one-third the preceding line's width. Explicit author line breaks, URLs, and mathematics keep
their existing handling. Unfixable runts remain advisory audit findings, subject to the existing
final-paragraph exemption. The original Djot remains unchanged.

## Equations

Use `$...$` for an equation-only paragraph or list item and `$$...$$` for a centered
display equation. Mixed prose and equations in one paragraph, list item, or table cell
are unsupported and produce a source-located error. Display delimiters may enclose one
line or appear on separate lines around a multiline expression:

```djot
The probability is:

$$\frac{2}{3}$$

$$\binom{7}{3}=35$$

$$
\begin{aligned}
p &= \frac{210}{3^7}\\
  &= \frac{210}{2187}\approx9.6\%
\end{aligned}
$$
```

The compiler uses local MathJax with STIX2 math fonts to generate self-contained SVG.
Equations remain editable in Djot; generated ODP/PDF equation glyphs are vector outlines.
Application-level equation editing is not required. Ordinary surrounding text remains text.

For a list of worked equations, author one equation per ordinary list item. Use
`\displaystyle` inside `$...$` for large fractions and binomial coefficients:

```djot
- $\displaystyle\binom{8}{6}=\frac{8!}{2!\cdot6!}=28$
- $\displaystyle\binom{8}{2}=\frac{8!}{6!\cdot2!}=28$
```

These items share the text block's spacing and list behavior. Native Djot forms such as
`H~0~` and `x^2^` continue to use native text; dollar-delimited math always uses MathJax.
The compiler does not guess which LaTeX expressions could be replaced with ordinary text.

Fractions, binomials, roots, integrals, sums, matrices, cases, aligned equations,
`\text{...}`, `\boldsymbol{...}`, and `\color{...}` are supported. Chemistry uses
`\ce{2H2 + O2 -> 2H2O}`. Define macros with `\newcommand` inside the expression that uses
them; definitions do not leak into other equations. This is MathJax's rich LaTeX math
syntax, not a general LaTeX document or arbitrary package runner.

Each equation occupies one measured SVG box. The compiler stacks whole equations and
intact native prose paragraphs; LibreOffice lays out the text inside each prose paragraph.
An equation-only table cell is also supported. Equations inherit authored text color.
Use `aligned` for intentional breaks in a long equation. Existing capacity reporting
applies when content needs smaller type. Paragraph/list reveals include their equations.

Inside math, write normal TeX commands, braces, underscores, and escaped percent signs (`\%`).
For a literal dollar in ordinary prose, use `\$`. Malformed equations report their source
location during compilation. See [../INSTALL.md](../INSTALL.md) for the local renderer dependencies.

Write ASCII source where practical.  In ordinary text, `&prime;` projects to the Unicode prime
character (U+2032).  Verbatim and raw content retain their literal characters.

## Reveals

Use one exact action line beside a block with a native destination.  `=> appear` attaches to the
following paragraph, image, or list.  `<= appear` attaches to the preceding object; after a list it
attaches to its final logical item.  `=> cascade appear` reveals the following list one top-level
item at a time in source order.

```djot
=> cascade appear
- Semiconservative replication
  - Preserves one parental strand.
- Complementary pairing
```

`multiple-choice` supplies its answer popup's reveal automatically. Use
[QUESTION_LAYOUTS.md](QUESTION_LAYOUTS.md) for its question/answer contract and the separate
`question-ask` and icebreaker `prompt` layouts, with authoring examples.

### Click-to-remove image covers

Place one opaque white cover immediately after its image in the same region:

```djot
![Punnett square](assets/punnett_square.png)

=> disappear
cover: 32.431 23.192 64.848 74.156
```

The four values are left, top, width, and height, as percentages of the displayed image.
The cover follows the image's final position and scale, including contain-fit margins within
its layout slot. It consumes no layout space. Cropping or replacing the image content requires
checking its relative cover bounds again.

This bounded feature accepts one cover per initially visible image, with `disappear` and no
attributes. It works in ordinary content regions as well as the `big-image` image region.
The ODP contains a native editable rectangle and an on-click exit effect. Static PDFs retain
the cover; use separate before/after state renders when reviewing its placement. An exported
animation tree and state renders do not establish actual slideshow click playback.

## Supported boundaries

Use the strict native lint command in [DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md) when strict
Djot compatibility matters. The presentation parser then gives native destinations to headings
at their layout-defined levels, paragraphs, nested lists, component images, links, inline
verbatim, and rectangular pipe tables without alignment metadata.

Raw HTML and XML tokens remain literal editable text under the current subset parser. Generic divs,
footnotes, raw blocks, definition lists, thematic breaks, Djot symbols, paired tilde or caret inline
forms, and inline images have no presentation surface. One-line attributes have native meaning only
for the color scopes and table attributes documented above. Whole-cell wrappers additionally
provide native formatting and `colspan` surfaces described above. Fenced code and block quotes are
recognized source forms that currently receive a native-destination diagnostic. Source-located
diagnostics make the available editable forms clear.
