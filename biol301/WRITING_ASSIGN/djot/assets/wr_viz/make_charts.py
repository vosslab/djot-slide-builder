"""Draw fictional charts for data visualization practice."""

import pathlib


#============================================
def main() -> None:
	"""Write the temperature and current chart SVGs."""
	path = pathlib.Path('biol301/WRITING_ASSIGN/djot/assets/wr_viz')
	head = (
		'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="430" viewBox="0 0 700 430">'
		'<title>{title}</title><desc>{desc}</desc><g font-family="Arial, sans-serif" fill="#20263c">'
	)
	body = (
		'<text x="350" y="36" text-anchor="middle" font-size="25" font-weight="bold">'
		'Illustrative daily high temperature</text>'
		'<text x="350" y="62" text-anchor="middle" font-size="18">Fictional data for practice</text>'
		'<path d="M80 100 V350 H665" fill="none" stroke="#20263c" stroke-width="3"/>'
		'<text x="30" y="110" font-size="18">\u00b0F</text>'
	)
	for value in range(90, 97, 2):
		y = 350 - (value - 90) * 38
		body += f'<path d="M75 {y} H665" stroke="#adb5c7" stroke-width="1"/>'
		body += f'<text x="65" y="{y + 6}" text-anchor="end" font-size="18">{value}</text>'
	for index, (day, value) in enumerate(zip(
		['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [92, 92, 92, 94, 94, 92, 92],
	)):
		x = 105 + index * 78
		y = 350 - (value - 90) * 38
		body += f'<rect x="{x}" y="{y}" width="46" height="{350 - y}" fill="#4269a1"/>'
		body += f'<text x="{x + 23}" y="{y - 10}" text-anchor="middle" font-size="20">{value}</text>'
		body += f'<text x="{x + 23}" y="380" text-anchor="middle" font-size="18">{day}</text>'
	description = 'Fictional daily high temperatures, 92 or 94 degrees Fahrenheit, shown on bars beginning at 90.'
	(path / 'temperature.drawn.svg').write_text(
		head.format(title='A truncated bar chart', desc=description) + body + '</g></svg>'
	)
	body = (
		'<text x="350" y="36" text-anchor="middle" font-size="25" font-weight="bold">'
		'Illustrative current by condition</text>'
		'<text x="350" y="62" text-anchor="middle" font-size="18">Fictional data for practice</text>'
		'<path d="M80 90 V350 H660" fill="none" stroke="#20263c" stroke-width="3"/>'
		'<text x="20" y="100" font-size="18">mA</text>'
	)
	for value in range(0, 11, 2):
		y = 350 - value * 24
		body += f'<path d="M75 {y} H660" stroke="#adb5c7" stroke-width="1"/>'
		body += f'<text x="65" y="{y + 6}" text-anchor="end" font-size="18">{value}</text>'
	for index, value in enumerate([4, 6, 5, 7, 6]):
		x = 120 + index * 100
		y = 350 - value * 24
		body += f'<rect x="{x}" y="{y}" width="55" height="{350 - y}" fill="#4269a1"/>'
		body += (
			f'<text x="{x + 27}" y="{y - 8}" text-anchor="middle" '
			'font-family="Times New Roman, serif" font-size="38">T</text>'
		)
		body += f'<text x="{x + 27}" y="380" text-anchor="middle" font-size="18">{chr(65 + index)}</text>'
	description = 'Five fictional current values with capital T letters above the bars.'
	(path / 'marks.drawn.svg').write_text(head.format(title='Marks above bars', desc=description) + body + '</g></svg>')


if __name__ == '__main__':
	main()
