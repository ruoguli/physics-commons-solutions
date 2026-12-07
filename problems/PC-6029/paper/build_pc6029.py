#!/usr/bin/env python3
"""Compile the PC-6029 manuscript with pdfLaTeX and BibTeX."""
from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
NAME = 'PC-6029_cubic_response'
BUILD = ROOT / 'pc6029_work' / 'build'
BUILD.mkdir(parents=True, exist_ok=True)
for tool in ('pdflatex', 'bibtex'):
    if not shutil.which(tool):
        raise SystemExit(f'{tool} was not found. Install a TeX distribution with LaTeX recommended packages and fonts.')
if not (ROOT / 'pc6029_figures' / 'population_pole_convergence.pdf').is_file():
    raise SystemExit('Missing figure. Run: python pc6029_figures/make_figure.py')

def run(command, cwd, logfile, env=None):
    result = subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True)
    (BUILD / logfile).write_text(result.stdout + result.stderr, encoding='utf-8')
    if result.returncode:
        print(result.stdout[-7000:])
        print(result.stderr[-2000:])
        raise SystemExit(result.returncode)

latex = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error',
         '-file-line-error', '-output-directory=' + str(BUILD), NAME + '.tex']
run(latex, ROOT, 'latex-1.txt')
env = os.environ.copy()
env['BIBINPUTS'] = str(ROOT) + os.pathsep + env.get('BIBINPUTS', '')
run(['bibtex', NAME], BUILD, 'bibtex.txt', env=env)
run(latex, ROOT, 'latex-2.txt')
run(latex, ROOT, 'latex-3.txt')
log = (BUILD / (NAME + '.log')).read_text(encoding='utf-8', errors='replace')
failures = [line for line in log.splitlines()
            if 'Overfull' in line or 'undefined' in line.lower()
            or 'Label(s) may have changed' in line]
if failures:
    print('\n'.join(failures))
    raise SystemExit('Resolve the reported layout/reference issues before releasing the PDF.')
shutil.copyfile(BUILD / (NAME + '.pdf'), ROOT / (NAME + '.pdf'))
shutil.copyfile(BUILD / (NAME + '.bbl'), ROOT / (NAME + '.bbl'))
print('Built:', ROOT / (NAME + '.pdf'))
