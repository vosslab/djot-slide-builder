"""Provide one format-neutral command line for presentation deck workflows."""

# Standard Library
import sys
import pathlib
import argparse
import json
import collections.abc

# Local Modules
import slide_lib.djot_lint
import slide_lib.djot_audit
import slide_lib.deck_stats
import slide_lib.capacity_report
import slide_lib.djot_errors
import slide_lib.layout_validation
import slide_lib.native_export
import slide_lib.terminal_output
import slide_lib.importers.odp_to_djot
import slide_lib.importers.odp_visibility
import slide_lib.image_area_audit
import slide_lib.concept_maps


ImportOperation = collections.abc.Callable[[pathlib.Path, pathlib.Path | None], None]


class CliUsageError(ValueError):
	"""Report a command combination that argparse cannot express directly."""


#============================================
def select_importer(source_suffix: str) -> ImportOperation:
	"""Select the Djot import operation for one imported-deck suffix."""
	importers = {".odp": slide_lib.importers.odp_to_djot.run_import}
	# ASVS 2.2.1: select import behavior only from the supported suffix allow list.
	if source_suffix.lower() not in importers:
		raise CliUsageError("import source must use the .odp extension")
	operation = importers[source_suffix.lower()]
	return operation


#============================================
def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
	"""Parse one presentation application command."""
	parser = argparse.ArgumentParser(description=__doc__)
	subparsers = parser.add_subparsers(dest="command", required=True)

	maps_parser = subparsers.add_parser("concept-maps",
		help="render BIOL 301 abstract CSVs with Concept Map Maker")
	maps_parser.add_argument("-f", "--format", dest="output_format",
		choices=("pdf", "svg", "both"), default="pdf")
	maps_parser.add_argument("--cmm", type=pathlib.Path,
		default=pathlib.Path.home() / "nsh/TYPESCRIPT/concept-map-maker",
		help="local Concept Map Maker checkout (default: %(default)s)")

	build_parser = subparsers.add_parser("build", help="build one deck or a deck folder")
	build_parser.add_argument("input_path", help="source deck or folder tree")
	build_parser.add_argument("-f", "--format", dest="output_format",
		choices=("all", "odp", "pdf"), default="all")
	capacity_parser = subparsers.add_parser("capacity",
		help="inspect capacity concerns without writing presentation artifacts")
	capacity_parser.add_argument("input_path", help="source deck or folder tree")
	stats_parser = subparsers.add_parser("stats", help="count slides, layouts, and authored visuals")
	stats_parser.add_argument("input_file", type=pathlib.Path, help="Djot deck or chapter manifest")
	stats_parser.add_argument("--json", action="store_true", help="output the counts and percentages as JSON")
	typography_parser = subparsers.add_parser("audit", help="report title wrapping and runts as JSON")
	typography_parser.add_argument("input_path", help="Djot source deck or folder tree")
	audit_parser = subparsers.add_parser("image-audit",
		help="compare source ODP image area with compiled Djot display area")
	audit_parser.add_argument("source", type=pathlib.Path)
	audit_parser.add_argument("converted", type=pathlib.Path)
	audit_parser.add_argument("--loss-threshold", type=float, default=30,
		help="relative area loss percentage that triggers a warning (default: 30)")

	import_parser = subparsers.add_parser("import", help="import one trusted ODP deck")
	import_parser.add_argument("input_file", type=pathlib.Path, help="trusted ODP")
	import_parser.add_argument("-o", "--output", dest="output_file", type=pathlib.Path)

	lint_parser = subparsers.add_parser("lint", help="validate extended-Djot source")
	lint_parser.add_argument("sources", nargs="+", type=pathlib.Path,
		help=".djot source or folder")
	lint_parser.add_argument("--native-executable", dest="native_executable",
		help="pinned Djot parser, formatter, or lint executable run once per source")
	lint_parser.add_argument("--native-argument", dest="native_arguments", action="append",
		default=[], help="one fixed argument to pass before each source path; may be repeated")
	lint_parser.add_argument("--require-native", dest="require_native", action="store_true",
		help="fail unless --native-executable names a pinned strict-Djot tool")

	visibility_parser = subparsers.add_parser("visibility",
		help="report resolved ODP slide visibility")
	visibility_parser.add_argument("input_file", type=pathlib.Path, help="trusted imported ODP")

	args = parser.parse_args(argv)
	return args


#============================================
def main(argv: list[str] | None = None) -> int:
	"""Dispatch one parsed command to its reusable application operation."""
	args = parse_args(argv)
	if args.command == "concept-maps":
		try:
			return slide_lib.concept_maps.build_maps(args.cmm.expanduser().resolve(), args.output_format)
		except (OSError, ValueError, RuntimeError) as error:
			print(f"Concept map build failed: {error}", file=sys.stderr)
			return 1
	if args.command == "stats":
		try:
			report = slide_lib.deck_stats.deck_statistics(args.input_file)
		except ValueError as error:
			print(f"Stats failed: {error}", file=sys.stderr)
			return 1
		print(json.dumps(report, indent=2) if args.json else slide_lib.deck_stats.format_report(report))
		return 0
	if args.command == "audit":
		try:
			report = slide_lib.djot_audit.audit(args.input_path)
		except (slide_lib.native_export.PresentationInputError, slide_lib.djot_errors.DjotParseError,
				slide_lib.layout_validation.LayoutError, slide_lib.capacity_report.PhysicalCapacityError) as error:
			print(f"Audit failed: {error}", file=sys.stderr)
			return 1
		print(json.dumps(report, indent=2))
		return 0
	if args.command == "image-audit":
		print(json.dumps(slide_lib.image_area_audit.audit(args.source, args.converted,
			args.loss_threshold), indent=2))
		return 0
	if args.command == "build":
		return slide_lib.terminal_output.run_build(args.input_path, args.output_format)
	if args.command == "capacity":
		return slide_lib.terminal_output.run_capacity(args.input_path)
	if args.command == "import":
		try:
			operation = select_importer(args.input_file.suffix)
		except CliUsageError as error:
			# ASVS 16.5.3: a usage validation failure stops before file processing.
			print(f"error: {error}", file=sys.stderr)
			return 2
		# ASVS 2.2.2 and 5.3.2: trusted importer operations validate file content and paths.
		operation(args.input_file, args.output_file)
		return 0
	if args.command == "lint":
		return slide_lib.djot_lint.run_lint(args.sources, args.native_executable,
			args.native_arguments, args.require_native)
	if args.command == "visibility":
		slide_lib.importers.odp_visibility.run_visibility(args.input_file)
		return 0
	raise RuntimeError(f"unknown command: {args.command}")
