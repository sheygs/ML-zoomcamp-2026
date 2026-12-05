"""Invoke the Lambda container started with `docker run -p 9000:8080 ...`.

Uses only the standard library, so any Python 3 works:

    python invoke_container.py
"""

from __future__ import annotations

import json
import sys
from urllib.request import Request, urlopen

URL = "http://localhost:9000/2015-03-31/functions/function/invocations"
SAMPLE_URL = "https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg"


def main() -> int:
    image_url = sys.argv[1] if len(sys.argv) > 1 else SAMPLE_URL
    request = Request(
        URL,
        data=json.dumps({"image_url": image_url}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=60) as response:
        result = json.load(response)

    print(json.dumps(result, indent=2))
    if result.get("statusCode") != 200:
        return 1

    body = json.loads(result["body"])
    print(f"\nQ6 answer: {body['straight_probability']:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
