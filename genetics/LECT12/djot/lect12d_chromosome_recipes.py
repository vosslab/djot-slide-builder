#!/usr/bin/env python3
"""Regenerate LECT12D chromosome scenes with the shared chromosome renderer.

Scene backdrops preserve source callouts and phenotype wording. Source evidence is
retained where its chromosome bands cannot be reconstructed. Use the repository bootstrap.
"""
# Standard Library
import base64
import subprocess
import zipfile
from pathlib import Path

# Local repo modules
import lxml.etree
import svg_tools._xml
import svg_tools.chromosome_topology as topology
import svg_tools.drawing
from genetics.LECT12.djot import lect12d_topology_recipes
from genetics.LECT12.djot import lect12d_ring_recipe
from svg_tools import chromosomes

NS = '{http://www.w3.org/2000/svg}'

REPO_ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
ASSETS = REPO_ROOT / 'genetics/LECT12/djot/assets/lect12d-chromo_alter_1-deletions'
SOURCE_ODP = REPO_ROOT / 'genetics/LECT12/lect12d-chromo_alter_1-deletions.odp'
SOURCE_IMAGES = {
	'image_015.png': 'Pictures/1000000100000297000001F40FF1B515.png',
	'image_006.png': 'Pictures/10000001000000F20000009DE3468877.png',
}

MODELS = {'deletion_overview': [('deletion-before',
																								[('A', '#D9C9EF', 64.0),
																									('B', '#D9C9EF', 64.0),
																									('C', '#D9C9EF', 64.0),
																									('D', '#B48CDE', 64.0),
																									('E', '#D9C9EF', 64.0),
																									('F', '#D9C9EF', 64.0),
																									('G', '#D9C9EF', 64.0),
																									('H', '#D9C9EF', 64.0)],
																								5,
																								62.0,
																								()),
																							('deletion-after',
																								[('A', '#D9C9EF', 64.0),
																									('B', '#D9C9EF', 64.0),
																									('C', '#D9C9EF', 64.0),
																									('E', '#D9C9EF', 64.0),
																									('F', '#D9C9EF', 64.0),
																									('G', '#D9C9EF', 64.0),
																									('H', '#D9C9EF', 64.0)],
																								4,
																								62.0,
																								(3,))],
	'duplication_overview': [('duplication-before',
																											[('A', '#D9C9EF', 64.0),
																												('B', '#B48CDE', 64.0),
																												('C', '#B48CDE', 64.0),
																												('D', '#D9C9EF', 64.0),
																												('E', '#D9C9EF', 64.0),
																												('F', '#D9C9EF', 64.0),
																												('G', '#D9C9EF', 64.0),
																												('H', '#D9C9EF', 64.0)],
																											5,
																											62.0,
																											()),
																										('duplication-after',
																											[('A', '#D9C9EF', 64.0),
																												('B', '#B48CDE', 64.0),
																												('C', '#B48CDE', 64.0),
																												('B', '#B48CDE', 64.0),
																												('C', '#B48CDE', 64.0),
																												('D', '#D9C9EF', 64.0),
																												('E', '#D9C9EF', 64.0),
																												('F', '#D9C9EF', 64.0),
																												('G', '#D9C9EF', 64.0),
																												('H', '#D9C9EF', 64.0)],
																											7,
																											62.0,
																											(3, 5))],
	'inversion_overview': [('inversion-before',
																									[('A', '#D9C9EF', 64.0),
																										('B', '#B48CDE', 64.0),
																										('C', '#B48CDE', 64.0),
																										('D', '#B48CDE', 64.0),
																										('E', '#D9C9EF', 64.0),
																										('F', '#D9C9EF', 64.0),
																										('G', '#D9C9EF', 64.0),
																										('H', '#D9C9EF', 64.0)],
																									5,
																									62.0,
																									()),
																								('inversion-after',
																									[('A', '#D9C9EF', 64.0),
																										('D', '#B48CDE', 64.0),
																										('C', '#B48CDE', 64.0),
																										('B', '#B48CDE', 64.0),
																										('E', '#D9C9EF', 64.0),
																										('F', '#D9C9EF', 64.0),
																										('G', '#D9C9EF', 64.0),
																										('H', '#D9C9EF', 64.0)],
																									5,
																									62.0,
																									(1, 4))],
	'translocation_overview': [('translocation-before-1',
																													[('A', '#B48CDE', 64.0),
																														('B', '#B48CDE', 64.0),
																														('C', '#D9C9EF', 64.0),
																														('D', '#D9C9EF', 64.0),
																														('E', '#D9C9EF', 64.0),
																														('F', '#D9C9EF', 64.0),
																														('G', '#D9C9EF', 64.0),
																														('H', '#D9C9EF', 64.0)],
																													5,
																													62.0,
																													()),
																												('translocation-before-2',
																													[('M', '#77CBDC', 64.0),
																														('N', '#77CBDC', 64.0),
																														('O', '#77CBDC', 64.0),
																														('P', '#C1E7EE', 64.0),
																														('Q', '#C1E7EE', 64.0),
																														('R', '#C1E7EE', 64.0)],
																													5,
																													62.0,
																													()),
																												('translocation-after-1',
																													[('M', '#77CBDC', 64.0),
																														('N', '#77CBDC', 64.0),
																														('O', '#77CBDC', 64.0),
																														('C', '#D9C9EF', 64.0),
																														('D', '#D9C9EF', 64.0),
																														('E', '#D9C9EF', 64.0),
																														('F', '#D9C9EF', 64.0),
																														('G', '#D9C9EF', 64.0),
																														('H', '#D9C9EF', 64.0)],
																													6,
																													62.0,
																													(3,)),
																												('translocation-after-2',
																													[('A', '#B48CDE', 64.0),
																														('B', '#B48CDE', 64.0),
																														('P', '#C1E7EE', 64.0),
																														('Q', '#C1E7EE', 64.0),
																														('R', '#C1E7EE', 64.0)],
																													4,
																													62.0,
																													(2,))],
	'deletion_parent': [('parent-intact',
																						[('', '#B8D9EC', 86.0),
																							('a+', '#E5ADC3', 86.0),
																							('b+', '#B8D5AB', 86.0),
																							('c+', '#CDB49D', 86.0),
																							('d+', '#F1BC8F', 86.0),
																							('e+', '#E7D17F', 86.0),
																							('f+', '#CDB4E6', 86.0)],
																						1,
																						52.0,
																						()),
																					('parent-deleted',
																						[('', '#B8D9EC', 86.0),
																							('a+', '#E5ADC3', 86.0),
																							('b+', '#B8D5AB', 86.0),
																							('f+', '#CDB4E6', 86.0)],
																						1,
																						52.0,
																						())],
	'mutant_tester': [('tester-1',
																				[('', '#B8D9EC', 86.0),
																					('a-', '#E5ADC3', 86.0),
																					('b-', '#B8D5AB', 86.0),
																					('c-', '#CDB49D', 86.0),
																					('d-', '#F1BC8F', 86.0),
																					('e-', '#E7D17F', 86.0),
																					('f-', '#CDB4E6', 86.0)],
																				1,
																				52.0,
																				()),
																			('tester-2',
																				[('', '#B8D9EC', 86.0),
																					('a-', '#E5ADC3', 86.0),
																					('b-', '#B8D5AB', 86.0),
																					('c-', '#CDB49D', 86.0),
																					('d-', '#F1BC8F', 86.0),
																					('e-', '#E7D17F', 86.0),
																					('f-', '#CDB4E6', 86.0)],
																				1,
																				52.0,
																				())],
	'deletion_progeny': [('progeny-wildtype-mutant',
																							[('', '#B8D9EC', 86.0),
																								('a-', '#E5ADC3', 86.0),
																								('b-', '#B8D5AB', 86.0),
																								('c-', '#CDB49D', 86.0),
																								('d-', '#F1BC8F', 86.0),
																								('e-', '#E7D17F', 86.0),
																								('f-', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							()),
																						('progeny-wildtype-intact',
																							[('', '#B8D9EC', 86.0),
																								('a+', '#E5ADC3', 86.0),
																								('b+', '#B8D5AB', 86.0),
																								('c+', '#CDB49D', 86.0),
																								('d+', '#F1BC8F', 86.0),
																								('e+', '#E7D17F', 86.0),
																								('f+', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							()),
																						('progeny-deletion-mutant',
																							[('', '#B8D9EC', 86.0),
																								('a-', '#E5ADC3', 86.0),
																								('b-', '#B8D5AB', 86.0),
																								('c-', '#CDB49D', 86.0),
																								('d-', '#F1BC8F', 86.0),
																								('e-', '#E7D17F', 86.0),
																								('f-', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							()),
																						('progeny-deletion-deleted',
																							[('', '#B8D9EC', 86.0),
																								('a+', '#E5ADC3', 86.0),
																								('b+', '#B8D5AB', 86.0),
																								('f+', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							())],
	'deletion_testcross_outcomes': [('chromosome-parent-intact',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('c+', '#CDB49D', 58.0),
																																			('d+', '#F1BC8F', 58.0),
																																			('e+', '#E7D17F', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-parent-deleted',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-tester-upper',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-tester-lower',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-gamete-intact',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('c+', '#CDB49D', 58.0),
																																			('d+', '#F1BC8F', 58.0),
																																			('e+', '#E7D17F', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-gamete-deleted',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-gamete-tester',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-wild-tester',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-wild-intact',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('c+', '#CDB49D', 58.0),
																																			('d+', '#F1BC8F', 58.0),
																																			('e+', '#E7D17F', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-uncovered-tester',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-uncovered-deleted',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		())]}

BACKDROPS = {
	'deletion_overview': '<svg xmlns="http://www.w3.org/2000/svg" width="980" height="340" viewBox="0 0 980 340" role="img" aria-labelledby="title desc"><title id="title">Deletion</title><desc id="desc">Before ABCDE, centromere, FGH; after ABCE, centromere, FGH. The D region is emphasized; red arrows mark source cuts. Hollow purple markers are centromeres; white zigzags mark joins. Single chromatids; equal gene spacing and subtle bands are schematic.</desc><text x="48" y="103" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">Before</text><text x="48" y="263" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">After</text><g transform="translate(218 60)"><g data-chromosome="deletion-before" /><path d="M 206.88 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 199.88 -15 L 206.88 -3 L 213.88 -15 Z" fill="#BD2929" /><path d="M 270.88 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 263.88 -15 L 270.88 -3 L 277.88 -15 Z" fill="#BD2929" /></g><g transform="translate(218 220)"><g data-chromosome="deletion-after" /></g></svg>',
	'duplication_overview': '<svg xmlns="http://www.w3.org/2000/svg" width="980" height="340" viewBox="0 0 980 340" role="img" aria-labelledby="title desc"><title id="title">Duplication</title><desc id="desc">Before ABCDE, centromere, FGH; after ABCBCDE, centromere, FGH. The BC region is emphasized; red arrows mark source cuts. Hollow purple markers are centromeres; white zigzags mark joins. Single chromatids; equal gene spacing and subtle bands are schematic.</desc><text x="48" y="103" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">Before</text><text x="48" y="263" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">After</text><g transform="translate(218 60)"><g data-chromosome="duplication-before" /><path d="M 64 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 57 -15 L 64 -3 L 71 -15 Z" fill="#BD2929" /><path d="M 192 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 185 -15 L 192 -3 L 199 -15 Z" fill="#BD2929" /></g><g transform="translate(218 220)"><g data-chromosome="duplication-after" /></g></svg>',
	'inversion_overview': '<svg xmlns="http://www.w3.org/2000/svg" width="980" height="340" viewBox="0 0 980 340" role="img" aria-labelledby="title desc"><title id="title">Inversion</title><desc id="desc">Before ABCDE, centromere, FGH; after ADCBE, centromere, FGH. The BCD region is emphasized; red arrows mark source cuts. Hollow purple markers are centromeres; white zigzags mark joins. Single chromatids; equal gene spacing and subtle bands are schematic.</desc><text x="48" y="103" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">Before</text><text x="48" y="263" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">After</text><g transform="translate(218 60)"><g data-chromosome="inversion-before" /><path d="M 64 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 57 -15 L 64 -3 L 71 -15 Z" fill="#BD2929" /><path d="M 256 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 249 -15 L 256 -3 L 263 -15 Z" fill="#BD2929" /></g><g transform="translate(218 220)"><g data-chromosome="inversion-after" /></g></svg>',
	'translocation_overview': '<svg xmlns="http://www.w3.org/2000/svg" width="980" height="580" viewBox="0 0 980 580" role="img" aria-labelledby="title desc"><title id="title">Reciprocal translocation</title><desc id="desc">ABCDE, centromere, FGH and MNOPQ, centromere, R exchange terminal AB and MNO. Products: MNOCDE, centromere, FGH and ABPQ, centromere, R. Color follows segment identity; red arrows mark B/C and O/P cuts; white zigzags mark joins, distinct from pale centromere collars. Single chromatids; spacing and decorative bands are schematic.</desc><text x="48" y="124" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">Before</text><text x="48" y="424" font-size="32" fill="#344651" text-anchor="start" font-family="Atkinson Hyperlegible Next">After</text><g transform="translate(218 50)"><g data-chromosome="translocation-before-1" /><path d="M 128 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 121 -15 L 128 -3 L 135 -15 Z" fill="#BD2929" /></g><g transform="translate(218 160)"><g data-chromosome="translocation-before-2" /><path d="M 192 -32 V -12" stroke="#BD2929" stroke-width="4" /><path d="M 185 -15 L 192 -3 L 199 -15 Z" fill="#BD2929" /></g><g transform="translate(218 350)"><g data-chromosome="translocation-after-1" /></g><g transform="translate(218 460)"><g data-chromosome="translocation-after-2" /></g></svg>',
	'deletion_parent': '<svg xmlns="http://www.w3.org/2000/svg" width="750" height="290" viewBox="0 0 750 290" role="img" aria-labelledby="title desc"><title id="title">Deletion heterozygote</title><desc id="desc">Two separate unreplicated homologs: a+ b+ c+ d+ e+ f+ and a+ b+ f+. Wildtype phenotype for all genes because the intact homolog supplies the deleted functions. Blue unlabeled arms precede the centromeres. Equal spacing and bands are schematic.</desc><text x="40" y="34" font-size="30" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">Wildtype phenotype for all genes</text><g transform="translate(40 57)"><g data-chromosome="parent-intact" /></g><g transform="translate(40 129)"><g data-chromosome="parent-deleted" /></g><text x="40" y="225" font-size="27" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">Intact homolog supplies the missing</text><text x="40" y="259" font-size="27" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">c, d and e functions.</text></svg>',
	'mutant_tester': '<svg xmlns="http://www.w3.org/2000/svg" width="750" height="290" viewBox="0 0 750 290" role="img" aria-labelledby="title desc"><title id="title">Recessive tester crossed with the deletion parent</title><desc id="desc">Two separate complete unreplicated homologs, each a- b- c- d- e- f-. The multiplication sign connects this tester to the parent, not the two homologs. Blue unlabeled arms precede the centromeres. Equal spacing and bands are schematic.</desc><text x="40" y="34" font-size="30" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">&#215; Recessive tester</text><g transform="translate(40 57)"><g data-chromosome="tester-1" /></g><g transform="translate(40 129)"><g data-chromosome="tester-2" /></g><text x="40" y="225" font-size="27" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">Homozygous recessive mutant</text><text x="40" y="259" font-size="27" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">for all six genes.</text></svg>',
	'deletion_progeny': '<svg xmlns="http://www.w3.org/2000/svg" width="750" height="460" viewBox="0 0 750 460" role="img" aria-labelledby="title desc"><title id="title">Two progeny genotypes and phenotypes</title><desc id="desc">Upper group: complete mutant homolog paired with complete wildtype homolog; all genes wildtype phenotype. Lower group: complete mutant homolog paired with a+ b+ f+ deletion homolog; wildtype a,b,f and mutant c,d,e. Deletion uncovers recessive c-,d-,e- alleles, which are hemizygous, not homozygous. Each rod is one unreplicated chromosome; blue unlabeled arms precede centromeres. Spacing and bands are schematic.</desc><text x="40" y="34" font-size="30" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">Wildtype phenotype for all genes</text><g transform="translate(40 56)"><g data-chromosome="progeny-wildtype-mutant" /></g><g transform="translate(40 122)"><g data-chromosome="progeny-wildtype-intact" /></g><text x="40" y="233" font-size="30" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">Wildtype a, b, f; mutant c, d, e</text><g transform="translate(40 255)"><g data-chromosome="progeny-deletion-mutant" /></g><g transform="translate(40 321)"><g data-chromosome="progeny-deletion-deleted" /></g><text x="40" y="425" font-size="27" fill="#172B3A" text-anchor="start" font-family="Atkinson Hyperlegible Next">Deletion uncovers recessive c, d, e alleles.</text></svg>',
	'deletion_testcross_outcomes': '<svg xmlns="http://www.w3.org/2000/svg" width="1562" height="1031.5" viewBox="0 0 1562 1031.5" role="img" aria-labelledby="title desc">\n<title id="title">Deletion testcross outcomes</title>\n<desc id="desc">A deletion heterozygote crossed to a recessive tester produces intact and deletion-bearing offspring. Eleven separate unreplicated chromosome rods preserve all 57 alleles and both phenotype outcomes. Each pale centromere lies in an unlabeled blue left arm before a. Equal locus pitch and sparse bands are schematic. The deleted homolog lacks c, d and e, shortening the rod by three regions. In the lower offspring those recessive loci are hemizygous, not homozygous. One tester gamete class crosses two parental gamete classes.</desc>\n<rect width="1562" height="1031.5" fill="white" />\n<g font-family="Atkinson Hyperlegible Next" fill="#202328">\n<g id="outcome-panels"><rect x="765" y="452" width="490" height="270" fill="#f3e391" /><rect x="765" y="732" width="490" height="280" fill="#f3e391" /></g>\n<g data-chromosome="chromosome-parent-intact" transform="translate(220 78)" /><g data-chromosome="chromosome-parent-deleted" transform="translate(220 147)" /><g data-chromosome="chromosome-tester-upper" transform="translate(755 78)" /><g data-chromosome="chromosome-tester-lower" transform="translate(755 147)" /><g data-chromosome="chromosome-gamete-intact" transform="translate(300 573)" /><g data-chromosome="chromosome-gamete-deleted" transform="translate(300 808)" /><g data-chromosome="chromosome-gamete-tester" transform="translate(785 370)" /><g data-chromosome="chromosome-offspring-wild-tester" transform="translate(785 483)" /><g data-chromosome="chromosome-offspring-wild-intact" transform="translate(785 545)" /><g data-chromosome="chromosome-offspring-uncovered-tester" transform="translate(785 761)" /><g data-chromosome="chromosome-offspring-uncovered-deleted" transform="translate(785 824)" /><text x="445" y="51" font-size="30" font-weight="700" text-anchor="middle">Wildtype chromosome</text>\n<text x="980" y="51" font-size="30" font-weight="700" text-anchor="middle">Mutant chromosome</text>\n<text x="710" y="151" font-size="40" font-weight="400" text-anchor="middle">&#215;</text>\n<g id="parent-process" fill="none" stroke="#272727" stroke-width="2.7"><path d="M285 215 V703 Q285 729 311 729 H526" /><path d="M506 720 L526 729 L506 738" /></g>\n<text x="546" y="738" font-size="26" font-weight="400" text-anchor="start">Gametes</text>\n<g id="tester-process" fill="none" stroke="#272727" stroke-width="2.7"><path d="M1050 215 V318" /><path d="M1041 297 Q1047 306 1050 318 Q1053 306 1059 297" /></g>\n<text x="1050" y="354" font-size="26" font-weight="400" text-anchor="middle">Gametes</text>\n<g id="callout-1"><rect x="12" y="230" width="222" height="478" fill="#d5e2f1" stroke="#4e81b3" stroke-width="1.4" />\n<text x="26" y="259" font-size="26" xml:space="preserve">An organism </text>\n<text x="26" y="288" font-size="26" xml:space="preserve">with these </text>\n<text x="26" y="317" font-size="26" xml:space="preserve">chromosomes </text>\n<text x="26" y="346" font-size="26" xml:space="preserve">has the wildtype </text>\n<text x="26" y="375" font-size="26" xml:space="preserve">phenotype for </text>\n<text x="26" y="404" font-size="26" xml:space="preserve"><tspan font-style="italic">a</tspan><tspan font-size="18" baseline-shift="super">+</tspan> through <tspan font-style="italic">f</tspan><tspan font-size="18" baseline-shift="super">+</tspan> </text>\n<text x="26" y="433" font-size="26" xml:space="preserve">because the </text>\n<text x="26" y="462" font-size="26" xml:space="preserve">wildtype </text>\n<text x="26" y="491" font-size="26" xml:space="preserve">chromosome </text>\n<text x="26" y="520" font-size="26" xml:space="preserve">provides the </text>\n<text x="26" y="549" font-size="26" xml:space="preserve">gene functions </text>\n<text x="26" y="578" font-size="26" xml:space="preserve">missing in the </text>\n<text x="26" y="607" font-size="26" xml:space="preserve">deleted </text>\n<text x="26" y="636" font-size="26" xml:space="preserve">chromosome.</text>\n</g>\n<g id="callout-2"><rect x="425" y="247" width="285" height="144" fill="#d5e2f1" stroke="#4e81b3" stroke-width="1.4" />\n<text x="439" y="276" font-size="26" xml:space="preserve">Chromosome </text>\n<text x="439" y="305" font-size="26" xml:space="preserve">deleted for region </text>\n<text x="439" y="334" font-size="26" xml:space="preserve">including genes <tspan font-style="italic">c</tspan><tspan font-size="18" baseline-shift="super">+</tspan> </text>\n<text x="439" y="363" font-size="26" xml:space="preserve">through <tspan font-style="italic">e</tspan><tspan font-size="18" baseline-shift="super">+</tspan></text>\n</g>\n<g id="callout-3"><rect x="1280" y="24" width="270" height="310" fill="#d5e2f1" stroke="#4e81b3" stroke-width="1.4" />\n<text x="1294" y="53" font-size="26" xml:space="preserve">Homozygous mutant </text>\n<text x="1294" y="82" font-size="26" xml:space="preserve">for recessive allele </text>\n<text x="1294" y="111" font-size="26" xml:space="preserve">of each of the genes </text>\n<text x="1294" y="140" font-size="26" xml:space="preserve"><tspan font-style="italic">a</tspan> through <tspan font-style="italic">f</tspan>; the </text>\n<text x="1294" y="169" font-size="26" xml:space="preserve">phenotype is mutant </text>\n<text x="1294" y="198" font-size="26" xml:space="preserve">for all the genes.</text>\n</g>\n<g id="callout-4"><rect x="1280" y="375" width="270" height="124" fill="#d5e2f1" stroke="#4e81b3" stroke-width="1.4" />\n<text x="1294" y="404" font-size="26" xml:space="preserve">All gametes carry </text>\n<text x="1294" y="433" font-size="26" xml:space="preserve">multiple recessive </text>\n<text x="1294" y="462" font-size="26" xml:space="preserve">alleles.</text>\n</g>\n<g id="callout-5"><rect x="1280" y="866" width="270" height="146" fill="#d5e2f1" stroke="#4e81b3" stroke-width="1.4" />\n<text x="1294" y="895" font-size="26" xml:space="preserve">The recessive alleles </text>\n<text x="1294" y="924" font-size="26" xml:space="preserve"><tspan font-style="italic">c</tspan><tspan font-size="18" baseline-shift="super">&#8722;</tspan>, <tspan font-style="italic">d</tspan><tspan font-size="18" baseline-shift="super">&#8722;</tspan>, and <tspan font-style="italic">e</tspan><tspan font-size="18" baseline-shift="super">&#8722;</tspan> are </text>\n<text x="1294" y="953" font-size="26" xml:space="preserve">uncovered by the </text>\n<text x="1294" y="982" font-size="26" xml:space="preserve">deletion.</text>\n</g>\n<g id="callout-leader-1" stroke="#28699e" fill="#28699e"><path d="M184 230 L216 205" fill="none" stroke-width="3" /><circle cx="216" cy="205" r="4.5" stroke="none" /></g>\n<g id="callout-leader-2" stroke="#28699e" fill="#28699e"><path d="M518 247 L432.88 206" fill="none" stroke-width="3" /><circle cx="432.88" cy="206" r="4.5" stroke="none" /></g>\n<g id="callout-leader-3" stroke="#28699e" fill="#28699e"><path d="M1280 147 L1221 143" fill="none" stroke-width="3" /><circle cx="1221" cy="143" r="4.5" stroke="none" /></g>\n<g id="callout-leader-4" stroke="#28699e" fill="#28699e"><path d="M1280 417 L1246 402" fill="none" stroke-width="3" /><circle cx="1246" cy="402" r="4.5" stroke="none" /></g>\n<g id="callout-leader-5" stroke="#28699e" fill="#28699e"><path d="M1280 939 L1160 960" fill="none" stroke-width="3" /><circle cx="1160" cy="960" r="4.5" stroke="none" /></g>\n<g id="phenotype-wild">\n<text x="805" y="652" font-size="28" font-weight="400" text-anchor="start">Phenotype:</text>\n<text x="805" y="687" font-size="28" font-weight="400" text-anchor="start">wildtype for all the genes</text>\n</g><g id="phenotype-uncovered">\n<text x="805" y="918.0" font-size="28" font-weight="400" text-anchor="start">Phenotype:</text>\n<text x="805" y="953.0" font-size="28" font-weight="400" text-anchor="start">wildtype for <tspan font-style="italic">a</tspan><tspan font-size="18" baseline-shift="super">+</tspan>, <tspan font-style="italic">b</tspan><tspan font-size="18" baseline-shift="super">+</tspan>, and <tspan font-style="italic">f</tspan><tspan font-size="18" baseline-shift="super">+</tspan>;</text>\n<text x="805" y="988.0" font-size="28" font-weight="400" text-anchor="start">mutant for <tspan font-style="italic">c</tspan><tspan font-size="18" baseline-shift="super">&#8722;</tspan>, <tspan font-style="italic">d</tspan><tspan font-size="18" baseline-shift="super">&#8722;</tspan>, and <tspan font-style="italic">e</tspan><tspan font-size="18" baseline-shift="super">&#8722;</tspan></text>\n</g></g></svg>',
}

def _model_from_regions(name: str, regions: list[tuple[str, str, float]],
	centromere: int | None) -> tuple[topology.Chromatid, dict[tuple[str, str], str]]:
	"""Translate the source's labelled rod into immutable shared-model material."""
	length = sum(length for _, _, length in regions)
	starts = []
	position = 0.0
	for index, (label, color, segment_length) in enumerate(regions):
		starts.append((position, f'region-{index}', label, color, segment_length))
		position += segment_length
	source_regions = tuple(topology.Region(region_id, start, start + segment_length)
		for start, region_id, _, _, segment_length in starts)
	genes = tuple(topology.Gene(f'locus-{index}', start + segment_length / 2, label)
		for index, (start, _, label, _, segment_length) in enumerate(starts) if label)
	sites = () if centromere is None else (
		topology.CentromericSite(f'{name}.cen', starts[centromere][0]),)
	source = topology.SourceMaterial(name, length, source_regions, genes, sites)
	model = topology.Chromatid(name, (topology.Span(source, name, 0, length),))
	palette = {(name, region_id): color for _, region_id, _, color, _ in starts}
	return model, palette


def _palette(model: topology.Chromatid,
	sources: dict[str, dict[str, str]]) -> dict[tuple[str, str], str]:
	"""Carry each source's authored region colors into a derived product."""
	return {(span.source.id, region.id): sources[span.source.id][region.id]
		for span in model.spans for region in span.source.regions}


def _gene_palette(model: topology.Chromatid,
	palette: dict[tuple[str, str], str]) -> dict[tuple[str, str], str]:
	"""Fill each allele card from the authored source region that carries it."""
	gene_colors = {}
	for source in {span.source.id: span.source for span in model.spans}.values():
		for gene in source.genes:
			region = next(region for region in source.regions
				if region.start <= gene.position <= region.stop)
			gene_colors[(source.id, gene.locus_id)] = palette[(source.id, region.id)]
	return gene_colors


def _derived_rods() -> dict[str, tuple[topology.Chromatid, dict[tuple[str, str], str]]]:
	"""Build every displayed rearrangement from the source rod it depicts."""
	def source(stem: str, index: int) -> tuple[topology.Chromatid, dict[str, dict[str, str]]]:
		name, regions, centromere, _thickness, _joins = MODELS[stem][index]
		model, palette = _model_from_regions(name, regions, centromere)
		return model, {name: {region_id: color for (source_id, region_id), color in palette.items()
			if source_id == name}}

	def finish(model: topology.Chromatid,
		sources: dict[str, dict[str, str]]) -> tuple[topology.Chromatid, dict[tuple[str, str], str]]:
		if len(topology.project_centromeres(model)) != 1:
			raise ValueError(f'{model.id} must display exactly one centromere')
		return model, _palette(model, sources)

	rods = {}
	before, colors = source('duplication_overview', 0)
	left, rest = topology.split(before, 1 / 8)
	bc, right = topology.split(rest, 2 / 7)
	after = topology.join(left, topology.copy(bc, 'duplication-copy'), bc, right)
	if tuple(gene.allele for gene in topology.project_genes(after)) != tuple('ABCBCDEFGH'):
		raise ValueError('Duplication must retain ABCBCDEFGH source order')
	rods['duplication-before'] = finish(before, colors)
	rods['duplication-after'] = finish(after, colors)

	before, colors = source('inversion_overview', 0)
	left, rest = topology.split(before, 1 / 8)
	bcd, right = topology.split(rest, 3 / 7)
	after = topology.join(left, topology.reverse(bcd), right)
	topology.validate_conservation((before,), (after,))
	if tuple(gene.allele for gene in topology.project_genes(after)) != tuple('ADCBEFGH'):
		raise ValueError('Inversion must retain ADCBEFGH source order')
	rods['inversion-before'] = finish(before, colors)
	rods['inversion-after'] = finish(after, colors)

	first, first_colors = source('translocation_overview', 0)
	second, second_colors = source('translocation_overview', 1)
	colors = first_colors | second_colors
	first_left, first_right = topology.split(first, 2 / 8)
	second_left, second_right = topology.split(second, 3 / 6)
	product_first = topology.join(second_left, first_right)
	product_second = topology.join(first_left, second_right)
	topology.validate_conservation((first, second), (product_first, product_second))
	if (tuple(gene.allele for gene in topology.project_genes(product_first)) != tuple('MNOCDEFGH')
		or tuple(gene.allele for gene in topology.project_genes(product_second)) != tuple('ABPQR')):
		raise ValueError('Reciprocal translocation must exchange the specified termini')
	rods['translocation-before-1'] = finish(first, colors)
	rods['translocation-before-2'] = finish(second, colors)
	rods['translocation-after-1'] = finish(product_first, colors)
	rods['translocation-after-2'] = finish(product_second, colors)

	intact, wild_colors = source('deletion_parent', 0)
	left, rest = topology.split(intact, 3 / 7)
	missing, right = topology.split(rest, 3 / 4)
	deleted = topology.join(left, right)
	topology.validate_conservation((intact,), (deleted, missing))
	if tuple(gene.allele for gene in topology.project_genes(deleted)) != ('a+', 'b+', 'f+'):
		raise ValueError('Deletion must retain the left arm and a+, b+, f+')
	rods['parent-intact'] = finish(intact, wild_colors)
	rods['parent-deleted'] = finish(deleted, wild_colors)

	tester = topology.homolog(intact, 'tester-source', alleles={
		f'locus-{index}': label + '-' for index, label in enumerate('abcdef', 1)})
	tester_colors = {'tester-source': next(iter(wild_colors.values()))}
	if tuple(gene.allele for gene in topology.project_genes(tester)) != tuple(label + '-' for label in 'abcdef'):
		raise ValueError('Tester must retain six recessive alleles')
	rods['tester-1'] = finish(topology.copy(tester, 'tester-1'), tester_colors)
	rods['tester-2'] = finish(topology.copy(tester, 'tester-2'), tester_colors)

	progeny_intact = topology.copy(intact, 'progeny-intact')
	progeny_deleted = topology.copy(deleted, 'progeny-deleted')
	rods.update({
		'progeny-wildtype-mutant': finish(topology.copy(tester, 'progeny-wild-tester'), tester_colors),
		'progeny-wildtype-intact': finish(progeny_intact, wild_colors),
		'progeny-deletion-mutant': finish(topology.copy(tester, 'progeny-deletion-tester'), tester_colors),
		'progeny-deletion-deleted': finish(progeny_deleted, wild_colors),
	})

	parent, parent_colors = source('deletion_testcross_outcomes', 0)
	left, rest = topology.split(parent, 3 / 7)
	missing, deleted = topology.split(rest, 3 / 4)
	deleted = topology.join(left, deleted)
	topology.validate_conservation((parent,), (deleted, missing))
	tester = topology.homolog(parent, 'outcome-tester', alleles={
		f'locus-{index}': label + '-' for index, label in enumerate('abcdef', 1)})
	tester_colors = {'outcome-tester': next(iter(parent_colors.values()))}
	for name, model, colors in (
		('chromosome-parent-intact', parent, parent_colors),
		('chromosome-parent-deleted', deleted, parent_colors),
		('chromosome-tester-upper', topology.copy(tester, 'outcome-tester-upper'), tester_colors),
		('chromosome-tester-lower', topology.copy(tester, 'outcome-tester-lower'), tester_colors),
		('chromosome-gamete-intact', topology.copy(parent, 'outcome-gamete-intact'), parent_colors),
		('chromosome-gamete-deleted', topology.copy(deleted, 'outcome-gamete-deleted'), parent_colors),
		('chromosome-gamete-tester', topology.copy(tester, 'outcome-gamete-tester'), tester_colors),
		('chromosome-offspring-wild-tester', topology.copy(tester, 'outcome-wild-tester'), tester_colors),
		('chromosome-offspring-wild-intact', topology.copy(parent, 'outcome-wild-intact'), parent_colors),
		('chromosome-offspring-uncovered-tester', topology.copy(tester, 'outcome-uncovered-tester'), tester_colors),
		('chromosome-offspring-uncovered-deleted', topology.copy(deleted, 'outcome-uncovered-deleted'), parent_colors),
	):
		rods[name] = finish(model, colors)
	return rods


def render_rods() -> None:
	"""Render source backdrops with the conserved chromatids they label."""
	rods = _derived_rods()
	for stem, models in MODELS.items():
		if stem == 'deletion_overview':
			continue  # lect12d_topology_recipes owns C47's conserved deletion scene.
		root = svg_tools._xml.parse(BACKDROPS[stem])
		for name, _regions, _centromere, thickness, _joins in models:
			model, palette = rods[name]
			# Keep the source's exact rod length and anchor positions, while leaving
			# enough longitudinal space for locus cards between slim collars.
			body_width = thickness * .65
			part = chromosomes.render_path(name, model, f'M0 0 H{model.length}',
				width=body_width, palette=palette, gene_palette=_gene_palette(model, palette),
				marker_size=(16, body_width * 1.3))
			placeholder = root.find('.//' + NS + 'g[@data-chromosome="' + name + '"]')
			placeholder.append(svg_tools._xml.parse('<g xmlns="http://www.w3.org/2000/svg">'
				+ part.fragment + '</g>'))
			placeholder.attrib.pop('data-chromosome')
		write_svg(root, ASSETS / (stem + '.drawn.svg'))


CHROMOSOME_COMPLEMENTS_BACKDROP = '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="620" viewBox="0 0 1200 620" role="img" aria-labelledby="complement-title complement-desc">\n		<title id="complement-title">Drosophila chromosome complements</title>\n		<desc id="complement-desc">Two Drosophila chromosome complements, XX on the left and XY on the right. Both contain two copies each of chromosomes 2, 3 and 4: four long bent autosomes and two small dot chromosomes. The lower pair contains two X rods on the left, and one X rod and one hooked Y on the right. Each complement contains eight separate chromosomes. Aligned positions support comparison; they do not depict pairing or a cell-cycle phase. Schematic, not to scale.</desc>\n		<rect width="1200" height="620" fill="#FFFFFF" />\n		<g id="complement-guides" fill="none" stroke="#D7E0E5" stroke-width="2">\n				<path d="M600 22 V568" />\n				<path d="M56 350 H544 M656 350 H1144" />\n		</g>\n		<g font-family="Atkinson Hyperlegible Next" text-anchor="middle" fill="#213547">\n				<g id="complement-XX">\n						<text x="300" y="67" font-size="48" font-weight="bold">XX</text>\n						<g id="complement-XX-autosomes">\n								<g id="complement-XX-pair-2">\n										<text x="126" y="313" font-size="34">2</text>\n								</g>\n								<g id="complement-XX-pair-3">\n										<text x="316" y="313" font-size="34">3</text>\n								</g>\n								<g id="complement-XX-pair-4">\n										<text x="488" y="313" font-size="34">4</text>\n								</g>\n						</g>\n						<g id="complement-XX-sex-chromosomes">\n								<text x="225" y="561" font-size="34" fill="#086898">X</text>\n								<text x="355" y="561" font-size="34" fill="#086898">X</text>\n						</g>\n				</g>\n				<g id="complement-XY" transform="translate(600,0)">\n						<text x="300" y="67" font-size="48" font-weight="bold">XY</text>\n						<g id="complement-XY-autosomes">\n								<g id="complement-XY-pair-2">\n										<text x="126" y="313" font-size="34">2</text>\n								</g>\n								<g id="complement-XY-pair-3">\n										<text x="316" y="313" font-size="34">3</text>\n								</g>\n								<g id="complement-XY-pair-4">\n										<text x="488" y="313" font-size="34">4</text>\n								</g>\n						</g>\n						<g id="complement-XY-sex-chromosomes">\n								<text x="225" y="561" font-size="34" fill="#086898">X</text>\n								<text x="355" y="561" font-size="34" fill="#417521">Y</text>\n						</g>\n				</g>\n				<text x="600" y="608" font-size="24" fill="#526879">Schematic, not to scale</text>\n		</g>\n</svg>'



def path_body(
	parent: lxml.etree._Element, name: str, regions: list[tuple[str, float]], path: str,
	thickness: float = 28, closed: bool = False, cut: bool = False,
	loci: tuple[tuple[str, complex], ...] = (),
) -> None:
	"""Paint an authored source path with the shared topology renderer."""
	if closed or loci:
		raise ValueError('Closed and locus-labelled paths are owned by the ring recipe')
	model, palette = _model_from_regions(name, [('', color, length) for color, length in regions], None)
	if cut:
		model = topology.Chromatid(model.id, model.spans, ('break', 'break'))
	part = chromosomes.render_path(name, model, path, width=thickness, palette=palette)
	parent.append(svg_tools._xml.parse('<g xmlns="http://www.w3.org/2000/svg">'+part.fragment+'</g>'))

def write_svg(root: lxml.etree._Element, path: Path) -> None:
	svg_tools.drawing.remove_canvas_background(root)
	body=lxml.etree.tostring(svg_tools.drawing.svg_root(root),encoding='unicode').encode('ascii','xmlcharrefreplace').decode('ascii')
	path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'+body,encoding='ascii')

def write_scene(stem: str, root: lxml.etree._Element) -> None:
	write_svg(root, ASSETS / (stem+'.drawn.svg'))

def render_complements() -> None:
	root = svg_tools._xml.parse(CHROMOSOME_COMPLEMENTS_BACKDROP)
	for complement in ['XX','XY']:
		group = root.find('.//' + NS + 'g[@id="complement-'+complement+'"]')
		bodies = lxml.etree.Element(NS+'g', {'id': 'shared-'+complement})
		group.insert(0,bodies)
		for x in [80,125]:
			path_body(bodies,complement+'-2-'+str(x),[('#54798D',1)],
				f'M{x} 126 C{x+24} 151 {x+46} 171 {x+48} 190 C{x+46} 210 {x+23} 233 {x} 258',21)
		for x in [270,315]:
			path_body(bodies,complement+'-3-'+str(x),[('#54798D',1)],
				f'M{x+48} 126 C{x+24} 151 {x+2} 171 {x} 190 C{x+2} 210 {x+25} 233 {x+48} 258',21)
		for x in [465,510]:
			path_body(bodies,complement+'-4-'+str(x),[('#54798D',1)],f'M{x} 204 L{x} 208',21)
		for i,x in enumerate([225,355]):
			if complement=='XY' and i==1:
				path_body(bodies,'XY-Y',[('#417521',1)],f'M{x} 499 C{x-3} 467 {x-3} 431 {x} 393 C{x+15} 393 {x+29} 402 {x+40} 413',25)
			else:
				path_body(bodies,complement+'-X-'+str(i),[('#086898',1)],f'M{x} 393 C{x-3} 428 {x-3} 471 {x} 512',25)
	write_scene('chromosome_complements',root)



def text_at(
	root: lxml.etree._Element, x: float, y: float, text: str, size: float = 22,
	color: str = '#344651', anchor: str = 'start',
) -> lxml.etree._Element:
	el=lxml.etree.SubElement(root,NS+'text',{'x':str(x),'y':str(y),'font-size':str(size),
		'fill':color,'text-anchor':anchor,'font-family':'Atkinson Hyperlegible Next'})
	el.text=text
	return el

def scene(width: float, height: float, title: str, desc: str) -> lxml.etree._Element:
	root=lxml.etree.Element(NS+'svg',{'width':str(width),'height':str(height),
		'viewBox':f'0 0 {width} {height}','role':'img','aria-labelledby':'title desc'})
	lxml.etree.SubElement(root,NS+'title',{'id':'title'}).text=title
	lxml.etree.SubElement(root,NS+'desc',{'id':'desc'}).text=desc
	return root

def photo(root: lxml.etree._Element, payload: bytes, width: float, height: float) -> None:
	# Embed the original source bytes, including any panel covered by an overlay.
	encoded = base64.b64encode(payload).decode('ascii')
	lxml.etree.SubElement(root,NS+'image',{'href':'data:image/png;base64,'+encoded,
		'width':str(width),'height':str(height)})


def source_image(name: str) -> bytes:
	"""Read a retained teaching image locally or from its recorded original ODP member."""
	member = SOURCE_IMAGES[name]
	path = ASSETS / name
	if path.is_file():
		payload = path.read_bytes()
	else:
		try:
			with zipfile.ZipFile(SOURCE_ODP) as archive:
				payload = archive.read(member)
		except (FileNotFoundError, KeyError, zipfile.BadZipFile) as error:
			raise FileNotFoundError(
				f'Could not find retained {name}: expected local {path} or {member} in source {SOURCE_ODP}.'
			) from error
	if payload[:8] != b'\x89PNG\r\n\x1a\n':
		raise ValueError(f'{name} must be a PNG teaching image')
	return payload



def main() -> None:
	"""Regenerate all D assets; conserved-material scenes are written last."""
	polytene_image = source_image('image_015.png')
	chromosome5_image = source_image('image_006.png')
	render_rods()
	render_complements()
	# C47, C49-C52 have their own conservation-backed writer; C48's ring scene is separate.
	lect12d_topology_recipes.build(ASSETS, polytene_image)
	lect12d_ring_recipe.build(ASSETS / 'direct_repeat_loop.drawn.svg')
	# Keep the empirical chromosome 5 micrograph from the course source.
	root = scene(968, 628, 'Cri-du-chat chromosome 5 pair',
		'The original chromosome 5 micrograph and adjacent banded schematic are retained, '
		'including the deleted-region label and comparison line.')
	photo(root, chromosome5_image, 968, 628)
	write_svg(root, ASSETS / 'chromosome5_mixed.svg')


if __name__ == '__main__':
	main()
