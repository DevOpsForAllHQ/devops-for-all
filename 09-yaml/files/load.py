import sys
from pprint import pprint

import yaml

with open(sys.argv[1]) as f:
    data = yaml.safe_load(f)
pprint(data, sort_dicts=False, width=60)
