"""Render a write-up (docs/bis-60-<date>.md) as one self-contained HTML page for reading in a browser.

Handles what that file uses: headings, paragraphs, bullet and numbered lists (one nested level), tables
(four or more columns become cards on a narrow screen), code fences, bold, inline code and <br>.

Run from the repo root:  python -I weights/bis60/render_html.py docs/bis-60-2026-12-09.md docs/bis-60-2026-12-09.html
"""
import html
import re
import sys

NL = chr(10)


def inline(text):
    out = []
    for p in re.split("(<br>)", text):
        if p == "<br>":
            out.append(p)
            continue
        p = html.escape(p, quote=False)
        p = re.sub("`([^`]+)`", lambda m: "<code>" + m.group(1) + "</code>", p)
        p = re.sub("[*][*]([^*]+)[*][*]", lambda m: "<strong>" + m.group(1) + "</strong>", p)
        out.append(p)
    return "".join(out)


def slug(text):
    return re.sub("[^a-z0-9]+", "-", text.lower()).strip("-")


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


LIST = re.compile("^( *)(-|[0-9]+[.]) (.*)$")
BLOCK_START = re.compile("^(#|[|]|```| *(-|[0-9]+[.]) )")

CSS = """
:root { --bg:#fbfaf7; --fg:#1d1c1a; --mut:#6a665e; --line:#dedad0; --card:#ffffff; --acc:#8a4b12; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#17161a; --fg:#e9e6df; --mut:#a29d92; --line:#35333a; --card:#1f1e23; --acc:#e0a45c; }
}
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
main { max-width:1150px; margin:0 auto; padding:20px 16px 64px; }
h1 { font-size:1.55rem; line-height:1.25; margin:8px 0 14px; }
h2 { font-size:1.25rem; margin:38px 0 10px; padding-top:14px; border-top:1px solid var(--line); }
h3 { font-size:1.05rem; margin:22px 0 8px; }
p, li { max-width:78ch; }
li { margin:4px 0; }
code { font:0.88em ui-monospace,Consolas,monospace; background:var(--card); border:1px solid var(--line); border-radius:4px; padding:0 4px; }
pre { background:var(--card); border:1px solid var(--line); border-radius:8px; padding:12px; overflow-x:auto; }
pre code { border:0; padding:0; white-space:pre-wrap; word-break:break-word; }
nav { display:flex; flex-wrap:wrap; gap:6px; margin:0 0 18px; }
nav a { font-size:0.85rem; color:var(--acc); text-decoration:none; border:1px solid var(--line); border-radius:999px; padding:3px 11px; background:var(--card); }
.tw { overflow-x:auto; margin:12px 0 18px; }
table { border-collapse:collapse; width:100%; font-size:0.92rem; background:var(--card); }
th, td { border:1px solid var(--line); padding:7px 9px; text-align:left; vertical-align:top; }
th { font-weight:600; color:var(--mut); font-size:0.8rem; text-transform:uppercase; letter-spacing:0.04em; }
table.cards td:first-child { font-weight:600; white-space:nowrap; }
@media (max-width:760px) {
  table.cards thead { display:none; }
  table.cards, table.cards tbody, table.cards tr, table.cards td { display:block; width:100%; }
  table.cards { background:transparent; }
  table.cards tr { background:var(--card); border:1px solid var(--line); border-radius:10px; margin:0 0 12px; padding:6px 12px 10px; }
  table.cards td { border:0; padding:5px 0; white-space:normal; }
  table.cards td::before { content:attr(data-label); display:block; color:var(--mut); font-size:0.72rem; text-transform:uppercase; letter-spacing:0.05em; font-weight:600; }
  table.cards td:first-child { font-size:1.05rem; color:var(--acc); }
  table.cards td:first-child::before { display:none; }
}
"""


def render(text):
    lines = text.replace(chr(13), "").split(NL)
    body, toc, title = [], [], "Write-up"
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            body.append("<pre><code>" + html.escape(NL.join(buf), quote=False) + "</code></pre>")
            continue
        m = re.match("^(#{1,3}) (.*)$", ln)
        if m:
            level, head = len(m.group(1)), m.group(2)
            if level == 1:
                title = head
                body.append("<h1>" + inline(head) + "</h1>")
                body.append("@@TOC@@")
            else:
                sid = slug(head)
                if level == 2:
                    toc.append((sid, head))
                body.append('<h%d id="%s">%s</h%d>' % (level, sid, inline(head), level))
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < n and lines[i].startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            head, data = rows[0], rows[2:]
            t = ['<div class="tw"><table class="%s"><thead><tr>' % ("cards" if len(head) >= 4 else "plain")]
            t += ["<th>" + inline(h) + "</th>" for h in head]
            t.append("</tr></thead><tbody>")
            for r in data:
                t.append("<tr>")
                for h, c in zip(head, r):
                    t.append('<td data-label="%s">%s</td>' % (html.escape(h), inline(c)))
                t.append("</tr>")
            t.append("</tbody></table></div>")
            body.append("".join(t))
            continue
        m = LIST.match(ln)
        if m:
            tag = "ul" if m.group(2) == "-" else "ol"
            out, open_sub, first = ["<%s>" % tag], False, True
            while i < n and LIST.match(lines[i]):
                mm = LIST.match(lines[i])
                if len(mm.group(1)) >= 2:
                    if not open_sub:
                        out.append("<ul>")
                        open_sub = True
                    out.append("<li>" + inline(mm.group(3)) + "</li>")
                else:
                    if open_sub:
                        out.append("</ul>")
                        open_sub = False
                    if not first:
                        out.append("</li>")
                    out.append("<li>" + inline(mm.group(3)))
                    first = False
                i += 1
            if open_sub:
                out.append("</ul>")
            out.append("</li></%s>" % tag)
            body.append("".join(out))
            continue
        buf = [ln]
        i += 1
        while i < n and lines[i].strip() and not BLOCK_START.match(lines[i]):
            buf.append(lines[i])
            i += 1
        body.append("<p>" + inline(" ".join(buf)) + "</p>")
    nav = "<nav>" + "".join('<a href="#%s">%s</a>' % (sid, html.escape(head)) for sid, head in toc) + "</nav>"
    content = NL.join(body).replace("@@TOC@@", nav)
    return ('<!DOCTYPE html>' + NL + '<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>" + html.escape(title) + "</title><style>" + CSS + "</style></head><body><main>" + NL
            + content + NL + "</main></body></html>" + NL)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    page = render(open(src, encoding="utf-8").read())
    open(dst, "w", encoding="utf-8", newline=NL).write(page)
    print("wrote", dst, len(page), "bytes")


if __name__ == "__main__":
    main()
