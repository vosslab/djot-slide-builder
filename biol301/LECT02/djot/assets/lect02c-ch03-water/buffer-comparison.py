"""Generate an original, idealized acid-addition comparison as editable SVG."""

# Standard Library
import math
import pathlib

KA = 10 ** -4.75
KW = 1e-14
TOTAL = 0.010  # mol/L, total weak acid plus conjugate base
H0 = KA
NA = TOTAL / 2 + KW / H0 - H0
STRONG_ANION = H0 - KW / H0


#============================================
def ph(acid_mmol: float, buffered: bool) -> float:
	"""Solve electroneutrality using ideal concentrations in constant volume."""
	added = acid_mmol / 1000

	def charge(h: float) -> float:
		if buffered:
			return h + NA - TOTAL * KA / (KA + h) - KW / h - added
		return h - KW / h - STRONG_ANION - added

	lo, hi = 1e-12, 1.0
	for _ in range(100):
		mid = (lo + hi) / 2
		if charge(mid) > 0:
			hi = mid
		else:
			lo = mid
	h = (lo + hi) / 2
	return -math.log10(h)


#============================================
def xcoord(x: float) -> float:
	return 123 + x / 8 * 690


#============================================
def ycoord(y: float) -> float:
	return 530 - (y - 2) / 3 * 400


#============================================
def path(buffered: bool) -> str:
	# Quadratic spacing resolves the rapid initial fall of the unbuffered line.
	points = [(8 * (i / 800) ** 2) for i in range(801)]
	return " ".join(
		f'{"M" if i == 0 else "L"}{xcoord(x):.2f},{ycoord(ph(x, buffered)):.2f}'
		for i, x in enumerate(points)
	)


#============================================
def main() -> None:
	svg = [
		'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 650" role="img" aria-labelledby="title desc">\n'
		'<title id="title">Two solutions respond to added acid</title>\n'
		'<desc id="desc">Calculated ideal model: both solutions start at pH 4.75. As strong acid is added, '
		'the dashed blue unbuffered solution falls rapidly; the solid magenta buffer falls more slowly at first '
		'and drops more steeply as its conjugate base is consumed.</desc>\n'
		'<g font-family="Atkinson Hyperlegible Next, Arial, sans-serif" fill="#20242b">\n'
		'<text x="123" y="40" font-size="27" font-weight="bold">Two solutions, same starting pH</text>\n'
		'<path d="M124 76h54" stroke="#A3006D" stroke-width="6"/>'
		'<text x="187" y="84" font-size="23">Buffer</text>\n'
		'<path d="M340 76h54" stroke="#1C4470" stroke-width="5" stroke-dasharray="12 7"/>'
		'<text x="403" y="84" font-size="23">Unbuffered</text>\n'
	]
	for y in range(2, 6):
		yy = ycoord(y)
		svg.append(
			f'<path d="M123 {yy:.2f}H813" stroke="#d6dce1" stroke-width="1.5"/>'
			f'<text x="104" y="{yy + 8:.2f}" text-anchor="end" font-size="23">{y}</text>'
		)
	for x in (0, 2, 4, 6, 8):
		xx = xcoord(x)
		svg.append(
			f'<path d="M{xx:.2f} 530v8" stroke="#20242b" stroke-width="2"/>'
			f'<text x="{xx:.2f}" y="565" text-anchor="middle" font-size="23">{x}</text>'
		)
	svg.append(
		'<path d="M123 130V530H813" fill="none" stroke="#20242b" stroke-width="2.5"/>\n'
		f'<path d="{path(False)}" fill="none" stroke="#1C4470" stroke-width="5" '
		'stroke-dasharray="12 7" stroke-linecap="round"/>\n'
		f'<path d="{path(True)}" fill="none" stroke="#A3006D" stroke-width="6" stroke-linecap="round"/>\n'
		f'<circle cx="123" cy="{ycoord(4.75):.2f}" r="6" fill="#20242b"/>\n'
		'<text x="47" y="332" transform="rotate(-90 47 332)" text-anchor="middle" font-size="26">pH</text>\n'
		'<text x="468" y="608" text-anchor="middle" font-size="25">Strong acid added (mmol per L)</text>\n'
		'<text x="468" y="639" text-anchor="middle" font-size="18" fill="#4a5056">'
		'Ideal model &#8226; constant volume &#8226; not measured data</text>\n'
		'</g></svg>'
	)
	output = pathlib.Path(__file__).with_name("buffer-comparison.drawn.svg")
	output.write_text("\n".join(svg) + "\n", encoding="utf-8")
	for x in (0, 1, 2, 4, 5, 6, 8):
		print(f"{x} mmol/L: buffer pH {ph(x, True):.3f}; unbuffered pH {ph(x, False):.3f}")


if __name__ == "__main__":
	main()
