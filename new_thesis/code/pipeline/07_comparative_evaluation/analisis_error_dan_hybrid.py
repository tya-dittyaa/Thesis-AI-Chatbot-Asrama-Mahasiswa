"""
Analisis error per tiket + jejak hybrid + ringkasan jumlah tiket.
Menulis 4 file markdown dan 2 CSV ke folder --out.

Letakkan di: pipeline/07_comparative_evaluation/analisis_error_dan_hybrid.py
Contoh:
  python pipeline/07_comparative_evaluation/analisis_error_dan_hybrid.py
  python pipeline/07_comparative_evaluation/analisis_error_dan_hybrid.py --run-dir pipeline/model_runs/gemini-3.7-flash

Hanya membaca CSV/JSON hasil; tidak memanggil API dan tidak membaca .env.
"""
import json
import argparse
from pathlib import Path

import pandas as pd

PIPE = Path(__file__).resolve().parent.parent
SHORT = {"Estate Department": "ED", "Operations": "OP", "Finance": "FN", "Marketing": "MR", "Student Support Office": "SO"}
ORDER = ["ED", "OP", "FN", "MR", "SO"]


def load(p):
    d = pd.read_csv(p)
    d["FeedbackHeaderID"] = d["FeedbackHeaderID"].astype(str)
    d["true"] = d["HandledDepartmentName"].map(SHORT).fillna(d["HandledDepartmentName"])
    d["pred"] = d["PredictedDepartmentName"].map(SHORT).fillna(d["PredictedDepartmentName"].astype(str))
    d["ok"] = (d["true"] == d["pred"]).astype(int)
    return d.set_index("FeedbackHeaderID")


def first_existing(*ps):
    for p in ps:
        if p and Path(p).exists():
            return Path(p)
    return None


def cell(x, n=None):
    s = "" if pd.isna(x) else str(x)
    s = s.replace("|", "/").replace("\n", " ").strip()
    return (s[:n] + "…") if n and len(s) > n else s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", default=None, help="Folder run (mis. pipeline/model_runs/gemini-3.7-flash). Default: folder results biasa.")
    ap.add_argument("--benchmark", default=None, help="CSV benchmark (untuk teks keluhan). Default: cari otomatis.")
    ap.add_argument("--out", default=None, help="Folder output. Default: 07_comparative_evaluation/results/analisis_error")
    ap.add_argument("--theta", type=float, default=None)
    ap.add_argument("--gate", default=None)
    a = ap.parse_args()

    rd = Path(a.run_dir) if a.run_dir else PIPE
    s1p = first_existing(rd / "00_classical_ml_baseline/results/classical_ml_predictions.csv",
                         PIPE / "00_classical_ml_baseline/results/classical_ml_predictions.csv")
    s2p = rd / "05_single_agent_baseline/results/baseline_predictions.csv"
    s3p = rd / "05b_single_agent_rag/results/single_agent_rag_predictions.csv"
    s4p = rd / "06_multi_agent_system/results/mas_predictions.csv"
    calp = first_existing(rd / "07_comparative_evaluation/results/dev_hybrid_calibration.json",
                          PIPE / "07_comparative_evaluation/results/dev_hybrid_calibration.json")
    S = {"S1": load(s1p), "S2": load(s2p), "S3": load(s3p), "S4": load(s4p)}
    ids = list(S["S4"].index)
    for k, d in S.items():
        assert set(d.index) == set(ids), f"{k}: ID tiket tidak sama dengan S4"

    bpath = first_existing(a.benchmark,
                           PIPE / "02_data_splitting/data/test_golden_benchmark_1000.csv",
                           PIPE / "02_data_splitting/data/test_golden_benchmark_500.csv")
    text = {}
    batch = {}
    if bpath:
        b = pd.read_csv(bpath)
        b["FeedbackHeaderID"] = b["FeedbackHeaderID"].astype(str)
        b = b[b["FeedbackHeaderID"].isin(ids)]
        if "CleanedComplaint" in b:
            text = dict(zip(b["FeedbackHeaderID"], b["CleanedComplaint"]))
        if "BenchmarkBatch" in b:
            batch = dict(zip(b["FeedbackHeaderID"], b["BenchmarkBatch"]))

    gate, theta = "conf_only", 0.85
    if calp:
        sel = json.loads(calp.read_text(encoding="utf-8")).get("selected_on_dev", {})
        gate, theta = sel.get("gate_mode", gate), float(sel.get("theta", theta))
    gate, theta = a.gate or gate, a.theta if a.theta is not None else theta

    out = Path(a.out) if a.out else PIPE / "07_comparative_evaluation/results/analisis_error"
    out.mkdir(parents=True, exist_ok=True)
    N = len(ids)

    # ---------- 1) Error per tiket ----------
    rows = []
    for t in ids:
        r4 = S["S4"].loc[t]
        c2, c3 = S["S2"].loc[t, "ok"], S["S3"].loc[t, "ok"]
        if r4["ok"]:
            etype = ""
        elif c3 == 1:
            etype = "chaining"
        elif c2 == 1:
            etype = "retrieval"
        else:
            etype = "intrinsic"
        rows.append({
            "FeedbackHeaderID": t, "Batch": batch.get(t, ""), "Benar": r4["true"],
            "S1": S["S1"].loc[t, "pred"], "S2": S["S2"].loc[t, "pred"], "S3": S["S3"].loc[t, "pred"], "S4": r4["pred"],
            "S1_ok": S["S1"].loc[t, "ok"], "S2_ok": c2, "S3_ok": c3, "S4_ok": r4["ok"],
            "S2_conf": S["S2"].loc[t, "ConfidenceScore"], "S4_conf": r4["ConfidenceScore"],
            "S4_error_type": etype, "SubjectCategory": r4.get("SubjectCategory", ""),
            "S4_FacilityItem": r4.get("FacilityItem", ""), "S4_RoutingReason": r4.get("RoutingReason", ""),
            "Keluhan": text.get(t, ""),
        })
    E = pd.DataFrame(rows)
    E["jumlah_skenario_salah"] = 4 - E[["S1_ok", "S2_ok", "S3_ok", "S4_ok"]].sum(axis=1)
    E.to_csv(out / "error_per_tiket.csv", index=False, encoding="utf-8")

    L = []
    L.append(f"# Daftar tiket yang salah diklasifikasi (N = {N})\n")
    L.append("Sumber: file prediksi S1–S4. Kolom S1–S4 berisi departemen tebakan tiap skenario; **tebal** = salah.\n")
    L.append("## Ringkasan jumlah error\n")
    L.append("| Skenario | Benar | Salah | Akurasi |\n|---|---|---|---|")
    for k in ["S1", "S2", "S3", "S4"]:
        ok = int(S[k]["ok"].sum())
        L.append(f"| {k} | {ok} | {N-ok} | {ok/N*100:.1f}% |")
    L.append("")
    w = E[E.S4_ok == 0]
    L.append(f"## Error S4 (MAS) menurut sumber: {len(w)} tiket\n")
    L.append("| Jenis | Arti | Jumlah | % |\n|---|---|---|---|")
    desc = {"intrinsic": "S2, S3, S4 sama-sama salah (keluhan memang ambigu)",
            "chaining": "S3 benar tapi S4 salah (informasi hilang saat estafet Agen 1 → Agen 2)",
            "retrieval": "S2 benar, S3 dan S4 salah (konteks handbook justru mengecoh)"}
    for k in ["intrinsic", "chaining", "retrieval"]:
        n = int((w.S4_error_type == k).sum())
        L.append(f"| {k} | {desc[k]} | {n} | {n/max(len(w),1)*100:.1f}% |")
    L.append(f"\nDari {len(w)} error S4, {int((w.S1_ok == 0).sum())} juga salah di S1, dan {int((w.jumlah_skenario_salah == 4).sum())} salah di keempat skenario.\n")
    L.append("## Matriks kebingungan S4 (baris = benar, kolom = tebakan)\n")
    cm = pd.crosstab(E["Benar"], E["S4"]).reindex(index=ORDER, columns=ORDER, fill_value=0)
    L.append("| Benar \\ Tebakan | " + " | ".join(ORDER) + " |\n|---" * 1 + "|---" * len(ORDER) + "|")
    for i in ORDER:
        L.append(f"| {i} | " + " | ".join(str(cm.loc[i, j]) for j in ORDER) + " |")
    L.append("")
    pairs = w.groupby(["Benar", "S4"]).size().sort_values(ascending=False)
    L.append("Pasangan salah terbanyak: " + ", ".join(f"{i}→{j} ({n})" for (i, j), n in pairs.head(6).items()) + ".\n")

    def fmt(r, k):
        return f"**{r[k]}**" if r[k + '_ok'] == 0 else r[k]

    L.append("## Daftar lengkap tiket yang salah di S4\n")
    L.append("Diurutkan per pasangan (benar → tebakan S4). Conf = confidence S4.\n")
    has_text = bool(text)
    hdr = "| # | ID (8 awal) | Benar | S1 | S2 | S3 | S4 | Conf | Jenis | Kategori portal |" + (" Keluhan |" if has_text else " Alasan routing S4 |")
    L.append(hdr + "\n|" + "---|" * (hdr.count("|") - 1))
    ws = w.assign(_p=w["Benar"] + "→" + w["S4"]).sort_values(["Benar", "S4", "S4_conf"])
    for n, (_, r) in enumerate(ws.iterrows(), 1):
        last = cell(r["Keluhan"], 160) if has_text else cell(r["S4_RoutingReason"], 120)
        L.append(f"| {n} | {r.FeedbackHeaderID[:8]} | {r.Benar} | {fmt(r,'S1')} | {fmt(r,'S2')} | {fmt(r,'S3')} | {fmt(r,'S4')} | "
                 f"{float(r.S4_conf):.2f} | {r.S4_error_type} | {cell(r.SubjectCategory, 30)} | {last} |")
    if not has_text:
        L.append("\n_Teks keluhan tidak ada di file prediksi. Jalankan script ini di komputer yang punya file benchmark CSV supaya kolom Keluhan terisi._")
    L.append("\nID lengkap dan semua kolom ada di `error_per_tiket.csv`.")
    (out / "01-daftar-error.md").write_text("\n".join(L), encoding="utf-8")

    # ---------- 1b) Contoh tiket benar dan contoh misrouting ----------
    import re as _re
    def mask(x):
        x = cell(x)
        x = _re.sub(r"\b(\+?62|0)8\d[\d\- ]{6,}\b", "[NO-HP]", x)
        x = _re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", x)
        x = _re.sub(r"\b\d{10,}\b", "[NOMOR]", x)
        return x
    def block(r, judul):
        o = [f"**{judul}** (ID {r.FeedbackHeaderID[:8]}, kategori portal: {cell(r.SubjectCategory)})\n"]
        o.append(f"> {mask(r.Keluhan) if r.Keluhan else '_(teks keluhan tidak tersedia; jalankan dengan file benchmark)_'}\n")
        o.append(f"- Departemen benar: **{r.Benar}**")
        o.append(f"- Tebakan: S1 {r.S1}, S2 {r.S2}, S3 {r.S3}, S4 {r.S4} (confidence S4 {float(r.S4_conf):.2f})")
        if r.S4_error_type:
            o.append(f"- Jenis error S4: {r.S4_error_type}")
        o.append(f"- Alasan routing Agen 2: {cell(r.S4_RoutingReason)}")
        o.append(f"- Fasilitas/objek yang diekstrak: {cell(r.S4_FacilityItem)}\n")
        return o
    C = ["# Contoh tiket dan contoh misrouting\n",
         "Teks keluhan sudah disamarkan otomatis untuk nomor HP, email, dan nomor panjang. "
         "**Cek manual sebelum dipakai di paper atau slide**: nama orang dan nomor kamar belum tentu tersamarkan.\n",
         "## A. Contoh tiket yang dirutekan benar oleh S4 (2 per departemen)\n"]
    for d in ORDER:
        ok = E[(E.Benar == d) & (E.S4_ok == 1)].sort_values("S4_conf", ascending=False)
        if has_text:
            ok = ok[ok.Keluhan.astype(str).str.len().between(40, 400)]
        for i, (_, r) in enumerate(ok.head(2).iterrows(), 1):
            C += block(r, f"{d} contoh {i}")
    C.append("## B. Contoh misrouting S4 untuk pasangan salah terbanyak (2 per pasangan)\n")
    for (i, j), n in pairs.head(6).items():
        C.append(f"### {i} → {j} ({n} tiket)\n")
        sub = w[(w.Benar == i) & (w.S4 == j)].sort_values("S4_conf", ascending=False)
        for k, (_, r) in enumerate(sub.head(2).iterrows(), 1):
            C += block(r, f"Contoh {k}")
    C.append("## C. Contoh per jenis error S4\n")
    for t in ["intrinsic", "chaining", "retrieval"]:
        sub = w[w.S4_error_type == t].sort_values("S4_conf", ascending=False)
        if len(sub):
            C.append(f"### {t}\n")
            for k, (_, r) in enumerate(sub.head(2).iterrows(), 1):
                C += block(r, f"Contoh {k}")
    C.append("## D. S4 sangat yakin tapi salah (confidence tertinggi)\n")
    for k, (_, r) in enumerate(w.sort_values("S4_conf", ascending=False).head(3).iterrows(), 1):
        C += block(r, f"Contoh {k}")
    (out / "04-contoh-tiket.md").write_text("\n".join(C), encoding="utf-8")

    # ---------- 2) Jejak hybrid ----------
    s2, s4 = S["S2"], S["S4"]
    conf = pd.to_numeric(s2["ConfidenceScore"], errors="coerce")
    low = conf.isna() | (conf < theta)
    if gate == "conf_only":
        esc = low
    elif gate == "fin_mkt_or_conf":
        esc = low | s2["pred"].isin(["FN", "MR"])
    else:
        esc = low | (s2["pred"] == "FN")
    H = pd.DataFrame({"S2": s2["pred"], "S2_ok": s2["ok"], "S2_conf": conf, "eskalasi": esc.astype(int),
                      "S4": s4["pred"], "S4_ok": s4["ok"], "Benar": s2["true"]})
    H["Hybrid"] = H["S4"].where(H.eskalasi == 1, H["S2"])
    H["Hybrid_ok"] = H["S4_ok"].where(H.eskalasi == 1, H["S2_ok"])
    H.reset_index().to_csv(out / "hybrid_per_tiket.csv", index=False, encoding="utf-8")
    e = H[H.eskalasi == 1]
    fixed = int(((e.S2_ok == 0) & (e.S4_ok == 1)).sum())
    broke = int(((e.S2_ok == 1) & (e.S4_ok == 0)).sum())
    bothw = int(((e.S2_ok == 0) & (e.S4_ok == 0)).sum())
    bothr = int(((e.S2_ok == 1) & (e.S4_ok == 1)).sum())
    ne = H[H.eskalasi == 0]

    lat2 = pd.to_numeric(s2["LatencySeconds"], errors="coerce")
    lat4 = pd.to_numeric(s4["TotalLatencySeconds"], errors="coerce")
    tok2 = pd.to_numeric(s2["TotalTokens"], errors="coerce")
    tok4 = pd.to_numeric(s4["TotalTokens"], errors="coerce")
    hl = lat2 + lat4.where(esc, 0)
    ht = tok2 + tok4.where(esc, 0)

    G = []
    G.append("# Cara kerja hybrid dan jejaknya per tiket\n")
    G.append("## Apa yang dilakukan hybrid\n")
    G.append("1. Setiap tiket **selalu** dikerjakan dulu oleh S2 (single agent): cepat dan murah. S2 memberi tebakan departemen dan *confidence* (0–1).")
    rule = {"conf_only": f"confidence S2 < {theta}",
            "finance_or_conf": f"S2 menebak Finance ATAU confidence S2 < {theta}",
            "fin_mkt_or_conf": f"S2 menebak Finance/Marketing ATAU confidence S2 < {theta}"}[gate]
    G.append(f"2. **Gate** memeriksa hasil S2. Aturan yang dipakai: **{rule}** (aturan `{gate}`).")
    G.append("3. Kalau gate tidak menyala, jawaban S2 langsung dipakai (jalur cepat).")
    G.append("4. Kalau gate menyala, tiket **dieskalasi** ke S4 (MAS 3 agen) dan jawaban S4 yang dipakai. Biaya tiket ini = biaya S2 + biaya S4, karena S2 sudah terlanjur jalan.")
    G.append("5. Gate hanya melihat keluaran S2. Field departemen dari portal (yang membocorkan label) tidak dipakai.")
    G.append("6. Aturan dan ambang dipilih di **dev set 50 tiket** yang terpisah dari benchmark, bukan di benchmark, supaya tidak ada *tuning* di data uji.\n")
    G.append("## Angka pada benchmark\n")
    G.append(f"| Hal | Jumlah |\n|---|---|\n| Total tiket | {N} |\n| Dijawab S2 saja (tidak eskalasi) | {len(ne)} ({len(ne)/N*100:.1f}%) |"
             f"\n| Dieskalasi ke S4 | {len(e)} ({len(e)/N*100:.1f}%) |")
    G.append(f"\nDari {len(e)} tiket yang dieskalasi:\n")
    G.append(f"| Hasil | Jumlah |\n|---|---|\n| S2 salah → S4 benar (diperbaiki) | {fixed} |\n| S2 benar → S4 salah (dirusak) | {broke} |"
             f"\n| Dua-duanya salah | {bothw} |\n| Dua-duanya benar | {bothr} |")
    G.append(f"\nEfek bersih eskalasi: {fixed} − {broke} = **{fixed-broke:+d} tiket**.\n")
    G.append(f"Dari {len(ne)} tiket yang tidak dieskalasi, S2 benar {int(ne.S2_ok.sum())} dan salah {int((ne.S2_ok==0).sum())}. "
             f"Tiket salah yang tidak tertangkap gate ini adalah S2 yang **yakin tapi salah** (confidence ≥ {theta}).\n")
    G.append("| Skenario | Akurasi | Median latensi (s) | Rata-rata token |\n|---|---|---|---|")
    G.append(f"| S2 | {H.S2_ok.mean()*100:.1f}% | {lat2.median():.2f} | {tok2.mean():,.0f} |")
    G.append(f"| S4 | {H.S4_ok.mean()*100:.1f}% | {lat4.median():.2f} | {tok4.mean():,.0f} |")
    G.append(f"| Hybrid | {H.Hybrid_ok.mean()*100:.1f}% | {hl.median():.2f} | {ht.mean():,.0f} |")
    G.append("\n## Per departemen\n")
    G.append("| Dept | Tiket | Eskalasi | Diperbaiki | Dirusak | Akurasi S2 | Akurasi Hybrid | Akurasi S4 |\n|---|---|---|---|---|---|---|---|")
    for d in ORDER:
        h = H[H.Benar == d]; he = h[h.eskalasi == 1]
        G.append(f"| {d} | {len(h)} | {len(he)} | {int(((he.S2_ok==0)&(he.S4_ok==1)).sum())} | {int(((he.S2_ok==1)&(he.S4_ok==0)).sum())} | "
                 f"{h.S2_ok.mean()*100:.0f}% | {h.Hybrid_ok.mean()*100:.0f}% | {h.S4_ok.mean()*100:.0f}% |")
    G.append("\n## Daftar tiket yang dieskalasi\n")
    G.append("| # | ID (8 awal) | Benar | S2 | Conf S2 | S4 | Hasil |\n|---|---|---|---|---|---|---|")
    lab = {(0, 1): "diperbaiki", (1, 0): "dirusak", (0, 0): "dua-duanya salah", (1, 1): "dua-duanya benar"}
    for n, (t, r) in enumerate(e.sort_values("S2_conf").iterrows(), 1):
        G.append(f"| {n} | {t[:8]} | {r.Benar} | {r.S2} | {r.S2_conf:.2f} | {r.S4} | {lab[(int(r.S2_ok), int(r.S4_ok))]} |")
    G.append("\nData lengkap ada di `hybrid_per_tiket.csv`.")
    (out / "02-penjelasan-hybrid.md").write_text("\n".join(G), encoding="utf-8")

    # ---------- 3) Ringkasan jumlah tiket ----------
    D = ["# Jumlah tiket di setiap tahap\n"]
    dd = PIPE / "02_data_splitting/data"
    tab = [("Tahap", "File", "Total") ]
    def cnt(p):
        try:
            x = pd.read_csv(p, usecols=["HandledDepartmentName"])
            return x["HandledDepartmentName"].map(SHORT).value_counts()
        except Exception:
            return None
    files = [("Data mentah 2015–2025", PIPE / "01_data_filtering/data/feedback_2015_2025.csv"),
             ("Setelah buang label noise", dd / "feedback_2015_2025_clean.csv"),
             ("Benchmark (uji)", bpath),
             ("Train pool (latih S1)", dd / "train_pool.csv"),
             ("Dev set hybrid", dd / "dev_set_50.csv")]
    D.append("| Tahap | Total | " + " | ".join(ORDER) + " |\n|---|---|" + "---|" * len(ORDER))
    for name, p in files:
        c = cnt(p) if p and Path(p).exists() else None
        if c is None:
            D.append(f"| {name} | (file tidak ditemukan) |" + " |" * len(ORDER))
        else:
            D.append(f"| {name} | {int(c.sum()):,} | " + " | ".join(f"{int(c.get(k,0)):,}" for k in ORDER) + " |")
    ar = dd / "anomaly_report.json"
    if ar.exists():
        j = json.loads(ar.read_text(encoding="utf-8"))
        D.append(f"\nLabel noise: {j.get('total_anomaly')} dari {j.get('total_raw')} tiket ({j.get('anomaly_rate_pct')}%), "
                 "semuanya tiket ED yang berisi kata kunci keuangan (bayar, kwh, tagihan, dll.).")
    D.append(f"\nBenchmark yang dianalisis di file ini: {N} tiket.")
    (out / "03-jumlah-tiket.md").write_text("\n".join(D), encoding="utf-8")
    print("Selesai ->", out)


if __name__ == "__main__":
    main()

