import re, html, sys, os, json
E = html.escape
TPL = "/home/claude/resume-builder/_shared/template/page1.dc.html"
c = json.load(open(sys.argv[1])); out_dc = sys.argv[2]; out_prev = sys.argv[3]
t = open(TPL).read()
t = re.sub(r"<title>.*?</title>", f"<title>{E(c['doc'])}</title>", t)
a = t.index('<p style="margin: 12px 0 0;'); b = t.index("\n</div>\n</x-dc>")
MONO = "'IBM Plex Mono', Menlo, monospace"
parts = []
parts.append(f'<p style="margin: 12px 0 0; font-family: {MONO}; font-size: 13px; line-height: 1.45; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: {{{{accent}}}}">{E(c["title"])}</p>\n<div style="height: 2px; background: #1B1E22; margin-top: 10px"></div>')
parts.append(f'<p style="margin: 36px 0 0; font-family: {MONO}; font-size: 12px; color: #4D545C">{E(c["date"])}</p>')
parts.append(f'<p style="margin: 6px 0 0; font-size: 14px; line-height: 1.5">{E(c["to"])}</p>')
parts.append(f'<p style="margin: 28px 0 0; font-size: 14px; line-height: 1.5">{E(c["greeting"])}</p>')
for para in c["body"]:
    parts.append(f'<p style="margin: 14px 0 0; font-size: 14px; line-height: 1.6">{E(para)}</p>')
parts.append(f'<p style="margin: 22px 0 0; font-size: 14px; line-height: 1.5">{E(c["signoff"])}</p>')
parts.append(f'<p style="margin: 22px 0 0; font-size: 14px; line-height: 1.5; font-weight: 700">Tobi Huebbe</p>')
body = "\n\n".join(parts)
dc = t[:a] + body + "\n" + t[b:]
open(out_dc, "w").write(dc)
FONTS = os.environ.get("FONTS", "/tmp/claude-0/-home-claude/5663aa71-f616-5db0-94ef-e445fd158c92/scratchpad/fonts")
ff = f"""@font-face{{font-family:'Archivo';src:url('file://{FONTS}/fontsource-variable-archivo-5.3.0/files/archivo-latin-wdth-normal.woff2') format('woff2');font-weight:100 900;font-stretch:62% 125%}}
""" + "".join(f"@font-face{{font-family:'IBM Plex Mono';src:url('file://{FONTS}/fontsource-ibm-plex-mono-5.3.0/files/ibm-plex-mono-latin-{w}-normal.woff2') format('woff2');font-weight:{w}}}\n" for w in (400,500,600))
p = re.sub(r'<script.*?</script>', '', dc, flags=re.S)
p = re.sub(r'<link[^>]*fonts\.g[^>]*>', '', p)
p = p.replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>','').replace('{{accent}}','#1D4E89')
p = p.replace('<style>', '<style>'+ff+'@page{size:816px 1056px;margin:0}', 1)
body_html = re.search(r'<body>(.*)</body>', p, re.S).group(1); head = re.search(r'<head>(.*)</head>', p, re.S).group(1)
open(out_prev,"w").write(f"<!doctype html><html><head>{head}</head><body><div class='pg'>{body_html}</div></body></html>")
words = sum(len(x.split()) for x in c["body"])
print("body words:", words)
