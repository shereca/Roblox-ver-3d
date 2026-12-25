#!/usr/bin/env python3
"""Caption satu kata (ASS, 720x1280)."""
import argparse

def waktu(t):
    cs = round(t * 100)
    return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"

p = argparse.ArgumentParser()
p.add_argument("masukan"); p.add_argument("keluaran")
p.add_argument("--durasi", type=float, help="bagi waktu otomatis dari naskah biasa")
a = p.parse_args()
teks = open(a.masukan, encoding="utf-8-sig").read()
if a.durasi:
    kata = teks.split()
    bobot = [len(k) + 3 for k in kata]
    t, data = 0.0, []
    for k, b in zip(kata, bobot):
        d = a.durasi * b / sum(bobot)
        data.append((t, t + d, k)); t += d
else:
    data = []
    for baris in teks.splitlines():
        if baris.strip():
            m, s, k = baris.split(maxsplit=2)
            data.append((float(m), float(s), k))

kepala = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: K,Poppins,90,&H00FFFFFF,&H00FFFFFF,&H00303030,&H80000000,-1,0,0,0,100,100,0,0,1,2,2,5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open(a.keluaran, "w", encoding="utf-8") as f:
    f.write(kepala)
    for m, s, k in data:
        k = k.strip('.,!?;:"()').upper().replace("{", "").replace("}", "")
        if k:
            f.write(f"Dialogue: 0,{waktu(m)},{waktu(s)},K,,0,0,0,,{{\\pos(360,1001)}}{k}\n")
