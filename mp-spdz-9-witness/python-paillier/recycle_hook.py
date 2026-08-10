# Recycle Hook for Chakra-Band Submodel
# This file is intentionally simple: it routes Paillier ops into your pavier.

import subprocess
import sys

band = sys.argv[1]
submodel_path = sys.argv[2]

subprocess.run([
    'python',
    'C:/pavier/chakra_recycler.py',
    '--band', band,
    '--input', submodel_path,
    '--output', f'{submodel_path}/recycled.json'
])
