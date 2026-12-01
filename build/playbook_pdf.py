#!/usr/bin/env python3
"""Render the Sell by Chat playbook to a print PDF via headless Chrome.

Run from build/:  python3 playbook_pdf.py

Deliberately self-contained print CSS rather than the site stylesheet: a page
built for a screen prints badly, and the PDF is the artefact people keep and
forward. A4, light background, real page breaks, every point kept whole.
"""
import io
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import playbook as pb

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT_PDF = os.path.join(ROOT, "assets", "media", "imadi-sell-by-chat-playbook.pdf")
LOGO = os.path.join(ROOT, "assets", "imadi-mark.png")

INK = "#0f1630"
BODY = "#3d4766"
MUTED = "#5f6886"
ACCENT = "#3b4fe0"
LINE = "#e3e6f3"
SOFT = "#f2f4fd"


def _b64_logo():
    import base64
    if not os.path.exists(LOGO):
        return ""
    with open(LOGO, "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode("ascii")


def build_html():
    logo = _b64_logo()
    logo_tag = (f'<img src="{logo}" alt="" class="logo">' if logo else "")

    points = []
    for n, head, body, action in pb.POINTS:
        points.append(f"""
        <section class="point">
          <div class="pnum">{n}</div>
          <div class="pbody">
            <h2>{pb.e(head)}</h2>
            <p>{pb.e(body)}</p>
            <p class="action"><strong>Do this today:</strong> {pb.e(action)}</p>
          </div>
        </section>""")

    contents = "".join(
        f'<li><span class="cn">{n}</span>{pb.e(head)}</li>' for n, head, _b, _a in pb.POINTS)

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{pb.e(pb.TITLE)}</title>
<style>
  @page {{ size: A4; margin: 17mm 16mm 20mm; }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin:0; padding:0; }}
  body {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
         color:{BODY}; font-size:10.3pt; line-height:1.55; }}
  h1, h2, h3, .pnum, .cover-sub {{ color:{INK}; }}

  /* ---- cover ---- */
  .cover {{ page-break-after: always; padding-top: 22mm; }}
  .logo {{ height: 34px; margin-bottom: 26mm; }}
  .eyebrow {{ color:{ACCENT}; font-size:8.6pt; letter-spacing:.14em;
             text-transform:uppercase; font-weight:700; margin:0 0 10px; }}
  h1 {{ font-size:27pt; line-height:1.14; margin:0 0 14px; letter-spacing:-.4pt; }}
  .cover-sub {{ font-size:12.4pt; line-height:1.45; font-weight:600; margin:0 0 20px; }}
  .cover p.intro {{ margin:0 0 26px; font-size:10.6pt; max-width:142mm; }}
  .by {{ border-top:1px solid {LINE}; padding-top:12px; font-size:9.4pt; color:{MUTED}; }}
  .by strong {{ color:{INK}; }}

  /* ---- contents ---- */
  .toc {{ page-break-after: always; }}
  .toc h2 {{ font-size:15pt; margin:0 0 14px; }}
  ol.toc-list {{ list-style:none; margin:0; padding:0; }}
  ol.toc-list li {{ padding:7.5px 0; border-bottom:1px solid {LINE};
                   font-size:10.2pt; color:{INK}; page-break-inside:avoid; }}
  .cn {{ display:inline-block; width:21px; color:{ACCENT}; font-weight:700; }}

  /* ---- points ---- */
  .point {{ display:flex; gap:11px; align-items:flex-start;
           page-break-inside:avoid; break-inside:avoid; margin:0 0 13px;
           border:1px solid {LINE}; border-radius:7px; padding:11px 13px; }}
  .pnum {{ flex:0 0 26px; height:26px; border-radius:6px; background:{SOFT};
          color:{ACCENT}; font-weight:700; font-size:12.5pt;
          display:flex; align-items:center; justify-content:center; }}
  .pbody {{ flex:1 1 auto; min-width:0; }}
  .point h2 {{ font-size:11.6pt; line-height:1.32; margin:1px 0 6px; }}
  .point p {{ margin:0 0 7px; }}
  .action {{ margin:0 !important; padding:7px 10px; background:{SOFT};
            border-left:2.5px solid {ACCENT}; border-radius:0 5px 5px 0;
            font-size:9.5pt; }}

  /* ---- closing ---- */
  .closing {{ page-break-before: always; }}
  .closing h2 {{ font-size:15pt; margin:0 0 12px; }}
  .closing p {{ margin:0 0 14px; }}
  .facts {{ border:1px solid {LINE}; border-radius:7px; padding:13px 15px;
           background:{SOFT}; font-size:9.6pt; margin-top:4px; }}
  .facts h3 {{ font-size:10.4pt; margin:0 0 7px; }}
  .cta {{ margin-top:18px; font-size:10.4pt; }}
  .cta a {{ color:{ACCENT}; text-decoration:none; font-weight:600; }}
  .foot {{ margin-top:22px; border-top:1px solid {LINE}; padding-top:11px;
          font-size:8.8pt; color:{MUTED}; }}
</style></head>
<body>

<div class="cover">
  {logo_tag}
  <p class="eyebrow">IMADI Tech &middot; Free playbook</p>
  <h1>{pb.e(pb.TITLE)}</h1>
  <p class="cover-sub">{pb.e(pb.SUBTITLE)}</p>
  <p class="intro">{pb.e(pb.INTRO)}</p>
  <div class="by">
    <strong>Maria Aziz</strong> &mdash; founder, IMADI Tech, Karachi<br>
    www.imadi.tech &middot; maria@imadi.tech &middot; WhatsApp 0315 3205484<br>
    Free to share, quote and print, with a link back.
  </div>
</div>

<div class="toc">
  <h2>The twelve points</h2>
  <ol class="toc-list">{contents}</ol>
</div>

{"".join(points)}

<div class="closing">
  <h2>{pb.e(pb.CLOSING_HEAD)}</h2>
  <p>{pb.e(pb.CLOSING)}</p>
  <div class="facts">
    <h3>Who wrote this</h3>
    <p style="margin:0;">{pb.e(pb.FOOTER_FACTS)}</p>
  </div>
  <p class="cta">
    The measured figures behind that paragraph, including what was never measured, are at<br>
    <a href="https://www.imadi.tech/whatsapp-automation-results/">www.imadi.tech/whatsapp-automation-results/</a>
  </p>
  <p class="foot">
    IMADI Tech is the automation studio founded and run by Maria Aziz in Karachi, at www.imadi.tech.
    It is a separate company from Imadi Technologies and from Imadi Innovations, and has no shared
    ownership or staff with either.
  </p>
</div>

</body></html>"""


def main():
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    tmp = "/tmp/playbook_print.html"
    io.open(tmp, "w", encoding="utf-8").write(build_html())

    cmd = [
        "google-chrome", "--headless", "--no-sandbox", "--disable-gpu",
        "--no-pdf-header-footer", "--virtual-time-budget=3000",
        "--print-to-pdf=" + OUT_PDF, "file://" + tmp,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not os.path.exists(OUT_PDF):
        print(r.stdout, r.stderr)
        raise SystemExit("PDF not produced")
    print("wrote %s (%.0f KB)" % (OUT_PDF, os.path.getsize(OUT_PDF) / 1024.0))


if __name__ == "__main__":
    main()
