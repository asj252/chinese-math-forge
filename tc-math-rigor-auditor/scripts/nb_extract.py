#!/usr/bin/env python3
"""Legacy path: execute the shared notebook extractor without changing argv."""
from pathlib import Path
import runpy
import sys

target = Path(__file__).resolve().parents[2] / 'math-rigor-auditor' / 'scripts' / 'nb_extract.py'
if not target.is_file():
    sys.stderr.write('Missing math-rigor-auditor; install it beside this compatibility skill.\n')
    sys.exit(1)
if __name__ == '__main__':
    runpy.run_path(str(target), run_name='__main__')
else:
    globals().update({k:v for k,v in runpy.run_path(str(target)).items() if not k.startswith('__')})
