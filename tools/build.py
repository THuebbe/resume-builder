import re, sys, html, os, json
RUN = os.environ["RUN"]
TPL = "/home/claude/resume-builder/_shared/template"
FONTS = os.environ.get("FONTS", "/tmp/claude-0/-home-claude/5663aa71-f616-5db0-94ef-e445fd158c92/scratchpad/fonts")
os.makedirs(RUN, exist_ok=True)
E = html.escape
MONO = "'IBM Plex Mono', Menlo, monospace"
def h2(t, first=False, top=20):
    m = "0 0 8px" if first else f"{top}px 0 8px"
    return f'<h2 style="margin: {m}; display: flex; align-items: center; gap: 12px; font-family: {MONO}; font-size: 12.5px; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: {{{{accent}}}}">{E(t)}<span style="flex: 1; height: 1px; background: #1B1E22"></span></h2>'
def p(t, mb=0, lh=1.45):
    return f'<p style="margin: 0 0 {mb}px; font-size: 14px; line-height: {lh}">{t}</p>'
def job(title, place, dates, overview):
    return (f'<p style="margin: 0 0 2px; display: flex; justify-content: space-between; align-items: baseline; gap: 16px; font-size: 14px; line-height: 1.45"><span><strong style="font-weight: 700">{E(title)}</strong>, Standard Bearings, <em>{E(place)}</em></span><span style="flex-shrink: 0; font-family: {MONO}; font-size: 12px; color: #4D545C">{E(dates)}</span></p>\n'
            f'<p style="margin: 0 0 8px; font-size: 14px; line-height: 1.45; font-style: italic; color: #3A4048">{E(overview)}</p>')
def ul(items, gap=5):
    lis = []
    for i, t in enumerate(items):
        mb = f"margin-bottom: {gap}px; " if i < len(items)-1 else ""
        lis.append(f'<li style="{mb}font-size: 14px; line-height: 1.45">{E(t)}</li>')
    return '<ul style="margin: 0; padding-left: 18px; list-style: square">\n' + "\n".join(lis) + '\n</ul>'
def bold(label, text): return f'<strong style="font-weight: 700">{E(label)}</strong> {E(text)}'

c = json.load(open(sys.argv[1]))
p1 = []
p1.append(f'<p style="margin: 12px 0 0; font-family: {MONO}; font-size: 13px; line-height: 1.45; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: {{{{accent}}}}">{E(c["title"])}</p>\n<div style="height: 2px; background: #1B1E22; margin-top: 10px"></div>')
p1.append(h2("Professional Summary")); p1.append(p(E(c["summary"])))
items = c["expertise"]
exp = " ".join('<span style="white-space: nowrap"><span style="display: inline-block">' + E(x) + '</span>' + ('' if i == len(items)-1 else '&nbsp;<span style="margin: 0 4px; color: #4D545C">|</span>') + '</span>' for i, x in enumerate(items))
p1.append(h2("Areas of Expertise")); p1.append(f'<p style="margin: 0; font-size: 14px; line-height: 1.6; text-align: justify; text-align-last: justify">{exp}</p>')
p1.append(h2("Career Highlights"))
for i,(l,t) in enumerate(c["highlights"]): p1.append(p(bold(l+":", t), mb=6 if i<len(c["highlights"])-1 else 0))
p1.append(h2("Professional Experience"))
j=c["job1"]; p1.append(job(j["title"], j["place"], j["dates"], j["overview"])); p1.append(ul(j["bullets"]))
p2 = []
p2.append(h2("Professional Experience, Continued", first=True))
j=c["job2"]; p2.append(job(j["title"], j["place"], j["dates"], j["overview"])); p2.append(ul(j["bullets"]))
p2.append(h2("Selected Projects", top=24))
for i,(l,t) in enumerate(c["projects"]): p2.append(p(bold(l+".", t), mb=10 if i<len(c["projects"])-1 else 0))
p2.append(h2("Technical Skills", top=24))
rows=[]
for k,v in c["skills"]:
    rows.append(f'<span style="font-family: {MONO}; font-size: 12px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase">{E(k)}</span>\n<span style="font-size: 14px">{E(v)}</span>')
p2.append('<div style="display: grid; grid-template-columns: 104px minmax(0, 1fr); column-gap: 14px; row-gap: 6px; align-items: baseline; font-size: 14px; line-height: 1.45">\n' + "\n".join(rows) + '\n</div>')
p2.append(h2("Education and Training", top=24)); p2.append(ul(c["education"], gap=4))

def splice(tpl_path, body, marker_start, title):
    t = open(tpl_path).read()
    t = re.sub(r"<title>.*?</title>", f"<title>{E(title)}</title>", t)
    a = t.index(marker_start); b = t.index("\n</div>\n</x-dc>")
    return t[:a] + body + "\n" + t[b:]
p1_body = "\n\n".join(p1)
p2_body = "\n\n".join(p2)
# page 1: keep template header, replace from title bar on
t1 = splice(f"{TPL}/page1.dc.html", p1_body, '<p style="margin: 12px 0 0;', c["doc"]+", Page 1")
t2 = splice(f"{TPL}/page2.dc.html", p2_body, '<h2 style="margin: 0 0 8px;', c["doc"]+", Page 2")
open(f"{RUN}/page1.dc.html","w").write(t1); open(f"{RUN}/page2.dc.html","w").write(t2)
# plain preview for measuring + PDF
ff = f"""@font-face{{font-family:'Archivo';src:url('file://{FONTS}/fontsource-variable-archivo-5.3.0/files/archivo-latin-wdth-normal.woff2') format('woff2');font-weight:100 900;font-stretch:62% 125%;font-style:normal}}
@font-face{{font-family:'Archivo';src:url('file://{FONTS}/fontsource-variable-archivo-5.3.0/files/archivo-latin-wdth-italic.woff2') format('woff2');font-weight:100 900;font-stretch:62% 125%;font-style:italic}}
""" + "".join(f"@font-face{{font-family:'IBM Plex Mono';src:url('file://{FONTS}/fontsource-ibm-plex-mono-5.3.0/files/ibm-plex-mono-latin-{w}-normal.woff2') format('woff2');font-weight:{w}}}\n" for w in (400,500,600))
def plain(t):
    t = re.sub(r'<script.*?</script>', '', t, flags=re.S)
    t = re.sub(r'<link[^>]*fonts\.g[^>]*>', '', t)
    t = t.replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>','')
    t = t.replace('{{accent}}', '#1D4E89').replace('<style>', '<style>'+ff+'@page{size:816px 1056px;margin:0}', 1)
    return t
pages = [plain(t1), plain(t2)]
bodies = [re.search(r'<body>(.*)</body>', x, re.S).group(1) for x in pages]
head = re.search(r'<head>(.*)</head>', pages[0], re.S).group(1)
combo = f"<!doctype html><html><head>{head}<style>.pg{{page-break-after:always}}</style></head><body>" + "".join(f'<div class="pg">{b}</div>' for b in bodies) + "</body></html>"
open(f"{RUN}/preview.html","w").write(combo)
print("ok")
