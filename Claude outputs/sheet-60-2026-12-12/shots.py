"""Screenshot pages of a sheet: python -I shots.py <sheet.html> <outdir> <page numbers...>"""
import sys, os, subprocess
src, outdir, pages = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3:]]
os.makedirs(outdir, exist_ok=True)
t = open(src, encoding="ascii").read()
CH = None
for c in ("C:/Program Files/Google/Chrome/Application/chrome.exe", "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
          os.path.expandvars("%LOCALAPPDATA%/Google/Chrome/Application/chrome.exe")):
    if os.path.exists(c): CH = c; break
assert CH, "chrome not found"
for n in pages:
    inj = "<style>.page{display:none} #p%d{display:flex}</style></head>" % n
    assert t.count("</head>") == 1
    f = os.path.join(outdir, "p%d.html" % n).replace(chr(92), "/")
    open(f, "w", encoding="ascii", newline=chr(10)).write(t.replace("</head>", inj))
    png = os.path.join(outdir, "p%d.png" % n).replace(chr(92), "/")
    if os.path.exists(png): os.remove(png)
    p = subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1340,590", "--screenshot=" + png,
                        "--virtual-time-budget=3000", "file:///" + f], capture_output=True, text=True)
    print(n, os.path.exists(png), os.path.getsize(png) if os.path.exists(png) else p.stderr[-300:])
