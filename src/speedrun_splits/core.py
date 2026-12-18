"""Speedrun core: delta vs PB, possible save, golds and consistency."""
DEMO = {"pb_total_sec": 3720, "current_total_sec": 3815, "sum_best_sec": 3540, "gold_splits": 4, "total_splits": 18, "resets": 23}
def _clamp(v, lo, hi): return max(lo, min(hi, float(v)))
def clock(sec):
    sec = int(round(abs(sec))); h, rem = divmod(sec, 3600); m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
def signed(sec): return ("+" if sec >= 0 else "-") + clock(sec)
def analyze(data):
    d = {**DEMO, **(data or {})}
    pb = _clamp(d["pb_total_sec"], 1, 86400); cur = _clamp(d["current_total_sec"], 1, 86400)
    sob = _clamp(d["sum_best_sec"], 1, 86400)
    total = _clamp(d["total_splits"], 1, 500); gold = _clamp(d["gold_splits"], 0, total)
    resets = _clamp(d["resets"], 0, 10000)
    delta = cur - pb; possible = max(0.0, pb - sob); gold_pct = gold / total * 100
    consistency = max(0.0, 100 - min(40.0, resets) - min(30.0, abs(delta) / pb * 300))
    if delta <= 0: rec = "pb_pace"
    elif resets >= 30: rec = "reset_less"
    elif possible > 240: rec = "practice_weak"
    elif delta <= 120: rec = "close_to_pb"
    else: rec = "practice_weak"
    return {
        "metrics": [{"k": "delta", "v": signed(delta)}, {"k": "possible_save", "v": clock(possible)},
                    {"k": "gold_pct", "v": f"{gold:.0f}/{total:.0f} · {gold_pct:.0f}%"}, {"k": "consistency", "v": f"{consistency:.0f}"}],
        "rows": [{"k": "pb_out", "v": clock(pb)}, {"k": "current_out", "v": clock(cur)},
                 {"k": "sum_best_out", "v": clock(sob)}, {"k": "resets_out", "v": f"{resets:.0f}"},
                 {"k": "recommendation", "v": "@rec_" + rec}],
        "hero": {"values": [pb, cur, sob], "labels": ["PB", "Current", "Sum of best"]},
        "delta_sec": delta, "possible_save_sec": possible, "gold_pct": gold_pct,
        "consistency": consistency, "recommendation": rec,
    }
def demo(): return analyze(DEMO)
def grafico_svg():
    r = demo(); vals = r["hero"]["values"]; labels = r["hero"]["labels"]; mx = max(vals + [1])
    bars = ""
    for i, (v, lab) in enumerate(zip(vals, labels)):
        h = 220 * v / mx; x = 110 + i * 190
        bars += f'<rect x="{x}" y="{300-h:.0f}" width="120" height="{h:.0f}" rx="14" fill="#4ade80" opacity="{0.5+0.22*i:.2f}"/>'
        bars += f'<text x="{x+60}" y="332" text-anchor="middle" fill="#e7edf7" font-size="17">{lab}</text>'
        bars += f'<text x="{x+60}" y="{286-h:.0f}" text-anchor="middle" fill="#ffffff" font-size="18" font-weight="bold">{clock(v)}</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 370">'
            '<rect width="720" height="370" fill="#0a0d14"/>'
            '<text x="40" y="46" fill="#f3f6fb" font-size="24" font-weight="bold">ARA 1770 — PB vs current vs sum of best</text>'
            + bars + '</svg>\n')
