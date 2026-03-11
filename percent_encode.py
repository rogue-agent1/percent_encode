#!/usr/bin/env python3
"""URL percent encoding/decoding (RFC 3986) — zero deps."""
import sys

UNRESERVED = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")

def percent_encode(s, safe=""):
    allowed = UNRESERVED | set(safe)
    return ''.join(c if c in allowed else ''.join(f'%{b:02X}' for b in c.encode('utf-8')) for c in s)

def percent_decode(s):
    result = bytearray(); i = 0
    while i < len(s):
        if s[i] == '%' and i+2 < len(s):
            result.append(int(s[i+1:i+3], 16)); i += 3
        else:
            result.extend(s[i].encode()); i += 1
    return result.decode('utf-8')

def encode_query(params):
    pairs = []
    for k, v in params.items():
        pairs.append(f"{percent_encode(str(k), safe='')}={percent_encode(str(v), safe='')}")
    return '&'.join(pairs)

def test():
    assert percent_encode("hello world") == "hello%20world"
    assert percent_encode("a/b?c=d") == "a%2Fb%3Fc%3Dd"
    assert percent_encode("café") == "caf%C3%A9"
    assert percent_decode("hello%20world") == "hello world"
    assert percent_decode("caf%C3%A9") == "café"
    q = encode_query({"name": "John Doe", "age": 30})
    assert "name=John%20Doe" in q
    print(f"encode('café') = {percent_encode('café')}")
    print(f"query = {q}")
    print("All tests passed!")

if __name__ == "__main__":
    if len(sys.argv) == 3:
        if sys.argv[1] == "encode": print(percent_encode(sys.argv[2]))
        else: print(percent_decode(sys.argv[2]))
    else: test()
