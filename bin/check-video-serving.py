#!/usr/bin/env python3
"""Check the preview server's video downloads and conditional range requests."""
from pathlib import Path
import hashlib
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:4000").rstrip("/")


def fetch(url, headers=None, method="GET"):
    try:
        response = urlopen(Request(url, headers=headers or {}, method=method), timeout=15)
    except HTTPError as error:
        if error.code != 304:
            raise
        response = error
    with response:
        return response.status, response.headers, response.read()


for movie in sorted((ROOT / "videos").glob("*.mp4")):
    data = movie.read_bytes()
    version = hashlib.sha256(data).hexdigest()[:12]
    url = f"{BASE_URL}/videos/{movie.name}?v={version}"
    status, headers, _ = fetch(url, method="HEAD")
    assert status == 200 and headers["Content-Type"] == "video/mp4", movie.name
    etag, modified = headers["ETag"], headers["Last-Modified"]
    byte_range = {"Range": "bytes=1024-2047"}
    cases = [
        ("ordinary range", byte_range, 206, data[1024:2048]),
        ("matching ETag", dict(byte_range, **{"If-Range": etag}), 206, data[1024:2048]),
        ("stale ETag", dict(byte_range, **{"If-Range": '"stale-version"'}), 200, data),
        ("matching date", dict(byte_range, **{"If-Range": modified}), 206, data[1024:2048]),
        ("stale date", dict(byte_range, **{"If-Range": "Thu, 01 Jan 1970 00:00:00 GMT"}), 200, data),
        ("validator without range", {"If-Range": etag}, 200, data),
        ("ordinary cache validation", {"If-None-Match": etag}, 304, b""),
    ]
    for name, request_headers, expected_status, expected_body in cases:
        status, response_headers, body = fetch(url, request_headers)
        assert status == expected_status, (movie.name, name, status)
        assert body == expected_body, (movie.name, name, "incorrect response bytes")
        if status == 206:
            assert response_headers["Content-Range"] == f"bytes 1024-2047/{len(data)}"
    print(f"{movie.name}: all seven serving checks passed")
