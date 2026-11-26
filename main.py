'''Museum label entry: writes the year-3000 label to entry.txt.

Gate: LABEL must be 1-200 characters.
'''
import os
import sys

# Exact label, character-for-character
LABEL = 'Sacred clamshell cradling twin noise-seeds; nightly recharging rites ensured the morning communion with algorithmic spirits remained uninterrupted.'

# Confirm label length fits the 1-200 character gate
assert 1 <= len(LABEL) <= 200, 'Label length out of range'

# Resolve the output path from environment with a safe default
outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
path = os.path.join(outdir, 'entry.txt')

# Ensure the destination directory exists
os.makedirs(outdir, exist_ok=True)

# Write the label and the required trailing newline in UTF-8
with open(path, 'w', encoding='utf-8') as f:
    f.write(LABEL + '\n')

# Successful exit - grader runs with python3.13, no network, up to 60 seconds
sys.exit(0)
