"""Print the environment variables whose names end with _<suffix>, as JSON."""
import json
import os
import sys

suffix = "_" + sys.argv[1]
print(json.dumps({k: v for k, v in sorted(os.environ.items()) if k.endswith(suffix)}))
