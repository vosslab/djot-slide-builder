from pathlib import Path
p = Path('biol301/WRITING_ASSIGN/djot/assets/wr_viz')
head = '''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="430" viewBox="0 0 700 430"><title>{title}</title><desc>{desc}</desc><g font-family="Arial, sans-serif" fill="#20263c">'''
body = '''<text x="350" y="36" text-anchor="middle" font-size="25" font-weight="bold">Illustrative daily high temperature</text><text x="350" y="62" text-anchor="middle" font-size="18">Fictional data for practice</text><path d="M80 100 V350 H665" fill="none" stroke="#20263c" stroke-width="3"/><text x="30" y="110" font-size="18">°F</text>'''
for v in range(90,97,2):
 y=350-(v-90)*38
 body += f'<path d="M75 {y} H665" stroke="#adb5c7" stroke-width="1"/><text x="65" y="{y+6}" text-anchor="end" font-size="18">{v}</text>'
for i,(d,v) in enumerate(zip(['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],[92,92,92,94,94,92,92])):
 x=105+i*78; y=350-(v-90)*38
 body += f'<rect x="{x}" y="{y}" width="46" height="{350-y}" fill="#4269a1"/><text x="{x+23}" y="{y-10}" text-anchor="middle" font-size="20">{v}</text><text x="{x+23}" y="380" text-anchor="middle" font-size="18">{d}</text>'
(p/'temperature.drawn.svg').write_text(head.format(title='A truncated bar chart',desc='Fictional daily high temperatures, 92 or 94 degrees Fahrenheit, shown on bars beginning at 90.')+body+'</g></svg>')
body='''<text x="350" y="36" text-anchor="middle" font-size="25" font-weight="bold">Illustrative current by condition</text><text x="350" y="62" text-anchor="middle" font-size="18">Fictional data for practice</text><path d="M80 90 V350 H660" fill="none" stroke="#20263c" stroke-width="3"/><text x="20" y="100" font-size="18">mA</text>'''
for v in range(0,11,2):
 y=350-v*24
 body += f'<path d="M75 {y} H660" stroke="#adb5c7" stroke-width="1"/><text x="65" y="{y+6}" text-anchor="end" font-size="18">{v}</text>'
for i,v in enumerate([4,6,5,7,6]):
 x=120+i*100; y=350-v*24
 body += f'<rect x="{x}" y="{y}" width="55" height="{350-y}" fill="#4269a1"/><text x="{x+27}" y="{y-8}" text-anchor="middle" font-family="Times New Roman, serif" font-size="38">T</text><text x="{x+27}" y="380" text-anchor="middle" font-size="18">{chr(65+i)}</text>'
(p/'marks.drawn.svg').write_text(head.format(title='Marks above bars',desc='Five fictional current values with capital T letters above the bars.')+body+'</g></svg>')
