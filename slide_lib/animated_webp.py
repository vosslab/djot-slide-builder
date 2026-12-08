"""Encode an animated WebP as an Impress-compatible GIF."""

import io

import PIL.Image

import slide_lib.odf_package


#============================================
def validate(image: PIL.Image.Image) -> None:
	"""Admit a WebP animation within the package's decoded palette budget."""
	if image.format != "WEBP" or not image.is_animated:
		raise ValueError("GIF fallback requires an animated WebP")
	# Each decoded GIF frame uses one byte per palette index.
	if image.width * image.height * image.n_frames > slide_lib.odf_package.MAX_MEMBER_BYTES:
		raise ValueError("WebP animation exceeds the GIF conversion limit")


#============================================
def to_gif(content: bytes) -> bytes:
	"""Encode full frames, keeping timing, looping, and transparent canvas."""
	frames: list[PIL.Image.Image] = []
	durations: list[int] = []
	with PIL.Image.open(io.BytesIO(content)) as source:
		validate(source)
		loop = source.info["loop"]
		white = PIL.Image.new("RGBA", source.size, "white")
		for index in range(source.n_frames):
			source.seek(index)
			rgba = source.convert("RGBA")
			# GIF uses a single transparent palette entry and 10 ms delay units.
			frame = PIL.Image.alpha_composite(white, rgba).convert("RGB").quantize(colors=255)
			palette = frame.getpalette()
			frame.putpalette(palette + [0]*(768 - len(palette)))
			transparent = rgba.getchannel("A").point([255]*128 + [0]*128)
			frame.paste(255, mask=transparent)
			frames.append(frame)
			durations.append((source.info["duration"] + 5)//10*10)
	with io.BytesIO() as output:
		frames[0].save(output, format="GIF", save_all=True, append_images=frames[1:],
			duration=durations, loop=loop, transparency=255, background=255,
			disposal=2, optimize=False)
		return output.getvalue()
