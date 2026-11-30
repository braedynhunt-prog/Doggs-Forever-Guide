import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
text = open(sys.argv[1], encoding="utf-8", newline="").read()
h = 0
for ch in text:
    c = ord(ch)
    if c > 0xFFFF:  # JS counts UTF-16 code units
        c -= 0x10000
        for u in (0xD800 + (c >> 10), 0xDC00 + (c & 0x3FF)):
            h = (h * 31 + u) % 1000000007
    else:
        h = (h * 31 + c) % 1000000007
n16 = sum(2 if ord(ch) > 0xFFFF else 1 for ch in text)
print("chars(utf16)", n16, "hash", h, "lines", text.count(chr(10)), "CR", text.count(chr(13)))
