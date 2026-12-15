"""Build caption groups + SRT from the VO word timings.

Raw whisper words (tools/vo_words_raw.json) are corrected to official spelling, shifted
to where each VO line is placed on the timeline, grouped, and written to
compositions/captions.html and ../docs/subtitles.srt.
Run: python3 tools/build_captions.py  (from the project folder)
"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
words = json.load(open(ROOT / "tools/vo_words_raw.json"))

# VO lines: (id, source start, source end, timeline start). Must match index.html <audio> clips.
LINES = [
    ("vo1", 0.00, 4.60, 0.30),
    ("vo2", 4.68, 7.98, 7.00),
    ("vo3", 8.04, 12.62, 27.00),
    ("vo4", 12.70, 16.58, 35.00),
    ("vo5", 16.66, 18.58, 39.30),
    ("vo6", 18.68, 25.48, 42.80),
    ("vo7", 25.58, 28.18, 50.60),
]
FIX = {"Park": "Pak", "Suden.": "Su Den.", "Suden,": "Su Den,", "Desember.": "Disember.",
       "Has": "Khas", "Permasjaya,": "Permas Jaya,"}
GOLD = {"RM175", "sahaja.", "4", "hari,", "24", "27", "Disember.", "Su Den.", "Su Den,", "Pak",
        "manjakan", "diri.", "lelaki", "wanita.", "tempah", "sekarang"}
# Hand-picked groups (word counts per caption) for natural phrasing, per line
GROUPING = {
    "vo1": [3, 3, 2, 3],
    "vo2": [2, 4, 3],
    "vo3": [3, 4],
    "vo4": [3, 4],
    "vo5": [5],
    "vo6": [4, 5, 3, 2, 3],
    "vo7": [2, 3],
}

out_groups = []
for lid, s0, s1, t0 in LINES:
    ws = [w for w in words if w["start"] >= s0 - 0.01 and w["start"] < s1]
    ws = [dict(text=FIX.get(w["text"], w["text"]), start=round(w["start"] - s0 + t0, 3),
               end=round(min(w["end"], s1) - s0 + t0, 3)) for w in ws]
    i = 0
    for n in GROUPING[lid]:
        g = ws[i:i + n]; i += n
        out_groups.append(dict(line=lid, words=g, start=g[0]["start"], end=g[-1]["end"]))
    assert i == len(ws), (lid, i, len(ws), [w["text"] for w in ws])

# Group windows: open 0.08 s early, hold until next group (max 0.35 s after last word)
for g in out_groups:
    g["show"] = round(max(0.1, g["start"] - 0.08), 3)
for k, g in enumerate(out_groups):
    nxt = out_groups[k + 1]["show"] if k + 1 < len(out_groups) else 99
    g["hide"] = round(min(g["end"] + 0.35, nxt - 0.02), 3)

def srt_t(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

srt = []
for k, g in enumerate(out_groups, 1):
    srt.append(f"{k}\n{srt_t(g['show'])} --> {srt_t(g['hide'])}\n{' '.join(w['text'] for w in g['words'])}\n")
(ROOT.parent / "docs/subtitles.srt").write_text("\n".join(srt), encoding="utf-8")

# Captions composition
items, js = [], []
for k, g in enumerate(out_groups):
    spans = []
    for j, w in enumerate(g["words"]):
        cls = "w gold" if w["text"] in GOLD else "w"
        spans.append(f'<span id="cap-{k}-{j}" class="{cls}">{html.escape(w["text"])}</span>')
    dur = round(g["hide"] - g["show"], 3)
    items.append(f'    <div id="cap-{k}" class="cap clip" data-start="{g["show"]}" data-duration="{dur}" data-track-index="0"><div class="pill">{" ".join(spans)}</div></div>')
    js.append(f'  tl.fromTo("#cap-{k} .pill", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.16, ease: "power2.out"}}, {g["show"]});')
    for j, w in enumerate(g["words"]):
        js.append(f'  tl.fromTo("#cap-{k}-{j}", {{opacity: 0.55}}, {{opacity: 1, duration: 0.08}}, {w["start"]});')
    js.append(f'  tl.to("#cap-{k} .pill", {{opacity: 0, duration: 0.12, ease: "power2.in"}}, {round(g["hide"] - 0.12, 3)});')

doc = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    /* Caption band: bottom edge at y 1240, centred on the frame axis x=540, inside the lower safe column x 300-780 */
    .cap {{ position: absolute; left: 300px; width: 480px; bottom: 680px; display: flex; justify-content: center; }}
    .pill {{
      display: inline-block; max-width: 480px; text-align: center; text-wrap: balance;
      padding: 12px 26px 14px; border-radius: 18px;
      background: rgba(6, 18, 46, 0.62); border: 1.5px solid rgba(212, 175, 55, 0.55);
      font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 40px; line-height: 1.18;
      color: #FFFDF8; letter-spacing: 0.005em; text-shadow: 0 2px 6px rgba(0,0,0,0.55);
    }}
    .w {{ display: inline-block; }}
    .gold {{ color: #F7D774; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(items)}
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
  window.__timelines["captions"] = tl;
  </script>
</template>
'''
(ROOT / "compositions/captions.html").write_text(doc, encoding="utf-8")
json.dump(out_groups, open(ROOT / "tools/caption_groups.json", "w"), ensure_ascii=False, indent=1)
for g in out_groups:
    print(f'{g["show"]:6.2f}-{g["hide"]:6.2f}  {" ".join(w["text"] for w in g["words"])}')
