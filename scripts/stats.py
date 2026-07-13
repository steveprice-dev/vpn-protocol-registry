#!/usr/bin/env python3
"""Print deterministic registry statistics as JSON."""

import json

from common import compute_statistics, load_protocols


if __name__ == "__main__":
    print(json.dumps(compute_statistics(load_protocols()), indent=2, sort_keys=True))
