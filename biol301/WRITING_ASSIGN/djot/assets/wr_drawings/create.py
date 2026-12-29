"""Draw schematic leaf observations for writing practice."""

import pathlib


#============================================
def main() -> None:
	"""Write the two leaf observation SVGs."""
	path = pathlib.Path('biol301/WRITING_ASSIGN/djot/assets/wr_drawings')
	head = (
		'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 425" role="img" '
		'aria-labelledby="figure-title figure-description">\n'
		'  <title id="figure-title">One leaf, two observations</title>\n'
		'  <desc id="figure-description">{desc}</desc>\n'
		'  <defs>\n'
		'    <marker id="arrow" markerWidth="9" markerHeight="8" refX="8" refY="4" '
		'orient="auto" markerUnits="userSpaceOnUse">\n'
		'      <path d="M0 0 9 4 0 8Z" fill="#19374a"/>\n'
		'    </marker>\n'
		'  </defs>\n'
		'  <g font-family="Atkinson Hyperlegible Next, Liberation Sans, Arial, sans-serif" '
		'fill="#19374a" stroke-linecap="round" stroke-linejoin="round">\n'
		'    <text x="440" y="50" text-anchor="middle" font-size="29" font-weight="700">'
		'One leaf, two observations</text>\n'
	)
	leaf = (
		'    <g transform="translate({x} {y})">\n'
		'    <g transform="scale({scale})">\n'
		'    <path d="M0 0 C-39 25 -78 63 -73 113 C-70 153 -47 182 0 212 '
		'C44 188 73 155 76 113 C79 69 49 28 0 0Z" stroke="#31705d" stroke-width="3" fill="#bee1bf" />\n'
		'    <path d="M0 9 C3 82 -5 140 0 212 Q4 221 2 230" stroke="#31705d" stroke-width="3.5" fill="none" />\n'
		'    <path d="M2 54 Q25 38 35 33" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    <path d="M1 75 Q-26 66 -43 49" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    <path d="M-1 98 Q34 77 59 70" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    <path d="M-2 119 Q-37 104 -63 86" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    <path d="M-3 139 Q35 125 68 104" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    <path d="M-3 159 Q-38 145 -62 125" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    <path d="M-2 177 Q32 166 53 151" stroke="#518b68" stroke-width="2" fill="none" />\n'
		'    </g>\n'
		'    </g>\n'
	)
	body = (
		leaf.format(x=224, y=164, scale='.64')
		+ leaf.format(x=634, y=71, scale='1.12')
		+ '    <path d="M364 191 H495" stroke="#19374a" stroke-width="2" fill="none" marker-end="url(#arrow)"/>\n'
	)
	labels = (
		'    <text x="223" y="350" text-anchor="middle" font-size="23" font-weight="700">{first}</text>\n'
		'    <text x="634" y="350" text-anchor="middle" font-size="23" font-weight="700">{later}</text>\n'
		'    <text x="440" y="399" text-anchor="middle" font-size="20" >{caption}</text>\n\n'
		'  </g>\n</svg>\n'
	)
	measurements = (
		'    <path d="M119 164 H133 M126 164 V300 M119 300 H133" stroke="#176994" stroke-width="2.3" fill="none" />\n'
		'    <path d="M754 71 H768 M761 71 V308 M754 308 H768" stroke="#176994" stroke-width="2.3" fill="none" />\n'
		'    <text x="108" y="240" text-anchor="end" font-size="20" >4 cm</text>\n'
		'    <text x="779" y="200" text-anchor="start" font-size="20" >7 cm</text>\n'
	)
	(path / 'leaf_diagnose.drawn.svg').write_text(
		head.format(desc='Two drawings show the same leaf at different times, without time labels or measurements.')
		+ body
		+ labels.format(
			first='First observation', later='Later observation',
			caption='Illustrative observation; sizes are schematic.',
		),
		encoding='utf-8',
	)
	(path / 'leaf_revealed.drawn.svg').write_text(
		head.format(desc='Fictional observation of a leaf on day 0 at 4 cm and day 14 at 7 cm, '
			'measured from blade base to tip without the petiole.')
		+ body + measurements
		+ labels.format(first='Day 0', later='Day 14', caption='Measure blade length from base to tip each time.'),
		encoding='utf-8',
	)


if __name__ == '__main__':
	main()
