import sys, pprint
from pathlib import Path

pprint.pprint(sys.path)
sys.path.append(str(Path(__file__).resolve().parent))

import MokuaiDemo2
MokuaiDemo2.hello2()
