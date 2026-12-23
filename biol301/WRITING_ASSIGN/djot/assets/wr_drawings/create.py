"""Draw schematic leaf observations and field notes for writing practice."""

import pathlib


#============================================
def main() -> None:
	"""Write the three illustrative SVGs."""
	path = pathlib.Path('biol301/WRITING_ASSIGN/djot/assets/wr_drawings')
	head = (
		'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="470" viewBox="0 0 1000 470">'
		'<title>{title}</title><desc>{desc}</desc><style>text{{font-family:Arial,sans-serif;fill:#182638}} '
		'.title{{font-size:28px;font-weight:bold}} .label{{font-size:25px}} .small{{font-size:21px}} '
		'.leaf{{fill:#b4dcb6;stroke:#286341;stroke-width:5}} '
		'.line{{fill:none;stroke:#305270;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}}</style>'
	)
	leaf = (
		'<g transform="translate({x}, {y}) scale({scale})">'
		'<path class="leaf" d="M0 0 C-80 -45 -75 -150 0 -205 C75 -150 80 -45 0 0Z"/>'
		'<path class="line" d="M0 0 L0 -185 M0 -70 L-42 -105 M0 -105 L39 -140"/></g>'
	)
	arrow = '<path class="line" d="M405 230 H570 M550 210 L570 230 L550 250"/>'
	for fixed in (False, True):
		title = 'Leaf growth: labelled timeline' if fixed else 'Leaf growth: missing timeline'
		parts = [
			head.format(title=title, desc='Illustrative drawings of a leaf at two observations.'),
			'<text x="500" y="45" text-anchor="middle" class="title">One leaf, two observations</text>',
			leaf.format(x=250, y=350, scale=.8), leaf.format(x=730, y=350, scale=1.25), arrow,
		]
		if fixed:
			parts += [
				'<text x="250" y="390" text-anchor="middle" class="label">Day 0: 4 cm</text>',
				'<text x="730" y="390" text-anchor="middle" class="label">Day 14: 7 cm</text>',
				'<text x="500" y="446" text-anchor="middle" class="small">'
				'Measure blade length from base to tip each time.</text>',
			]
		else:
			parts += [
				'<text x="250" y="390" text-anchor="middle" class="label">First observation</text>',
				'<text x="730" y="390" text-anchor="middle" class="label">Later observation</text>',
				'<text x="500" y="446" text-anchor="middle" class="small">'
				'Illustrative observation; sizes are schematic.</text>',
			]
		filename = 'leaf_revealed.drawn.svg' if fixed else 'leaf_diagnose.drawn.svg'
		(path / filename).write_text(''.join(parts) + '</svg>')
	parts = [
		head.format(
			title='Two field observation notes',
			desc='An unspecified animal observation beside a defined count of bird visits.',
		),
		'<text x="500" y="44" text-anchor="middle" class="title">Two ways to record an observation</text>',
		'<path d="M500 65 V450" stroke="#aab9c5" stroke-width="3"/>',
		'<text x="250" y="92" text-anchor="middle" class="title">A</text>',
		'<text x="750" y="92" text-anchor="middle" class="title">B</text>',
		'<g fill="#7994a7"><path d="M95 195 Q135 155 175 195 Q135 180 95 195Z"/>'
		'<path d="M595 195 Q635 155 675 195 Q635 180 595 195Z"/>'
		'<path d="M765 185 Q805 145 845 185 Q805 170 765 185Z"/></g>',
		'<text x="250" y="275" text-anchor="middle" class="label">Birds visited a tree.</text>',
		'<text x="750" y="270" text-anchor="middle" class="label">Bird visits to one tree:</text>',
		'<text x="750" y="310" text-anchor="middle" class="label">3 in the first 10 minutes</text>',
		'<text x="750" y="350" text-anchor="middle" class="label">7 in the next 10 minutes</text>',
		'<text x="750" y="412" text-anchor="middle" class="small">Illustrative counts; no cause inferred.</text>',
		'</svg>',
	]
	(path / 'visits_contrast.drawn.svg').write_text(''.join(parts))


if __name__ == '__main__':
	main()
