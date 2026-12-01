import sys
import tomllib
from pathlib import Path
actual = tomllib.loads(Path('pyproject.toml').read_text())['tool']['dispatch']['version']
print(f'dependency version: {actual}')
if actual != '1.1':
    print('expected 1.1', file=sys.stderr)
    sys.exit(1)
