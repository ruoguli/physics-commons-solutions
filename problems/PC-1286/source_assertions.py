from pathlib import Path
p2111=Path('paper2111_text.txt').read_text()
p2510=Path('paper2510_text.txt').read_text()
p2604=Path('paper2604_text.txt').read_text()
def norm(t): return t.replace('\u2009',' ').replace('\u202f',' ').replace('\xa0',' ')
checks={
 'Nichol 2m':('2',p2111),
 'Nichol 9ms':('mean duration of 9',p2111),
 'Nichol 500ms':('500',p2111),
 'Cui rate':('0.011',p2510),
 'Cui fidelity':('95.9',p2510),
 'Cui 1.2km':('1.2',p2510),
 'Krelina clock network':('2.5 Quantum Network of Clocks',p2604),
}
for name,(needle,text) in checks.items():
 text=norm(text)
 assert needle in text, (name,needle)
 print('PASS',name,repr(needle))
