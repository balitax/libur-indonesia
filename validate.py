#!/usr/bin/env python3
"""Cek semua JSON sebelum terbit. Jalankan: python3 validate.py"""
import datetime as dt, glob, json, sys

TETAP = ("01-01", "05-01", "06-01", "08-17", "12-25")
errors = []

def load(path):
    try:
        return json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"{path}: {e}")

index = load("index.json") or {}
versions = index.get("tahun", {})
files = {p[:-5]: load(p) for p in sorted(glob.glob("[0-9][0-9][0-9][0-9].json"))}

for year in sorted(set(versions) | set(files)):
    d = files.get(year)
    if d is None:
        errors.append(f"{year}.json tidak ada atau rusak"); continue
    if year not in versions:
        errors.append(f"{year} belum didaftarkan di index.json"); continue
    if d.get("tahun") != int(year):
        errors.append(f"{year}.json: isi 'tahun' tidak sama dengan nama file")
    if d.get("versi") != versions[year] or not isinstance(d.get("versi"), int):
        errors.append(f"{year}: versi di file ({d.get('versi')}) beda dengan index.json ({versions[year]})")
    seen = set()
    for i, h in enumerate(d.get("libur", []), 1):
        where = f"{year}.json baris libur ke-{i}"
        try:
            date = dt.date.fromisoformat(h.get("tanggal", ""))
        except (TypeError, ValueError):
            errors.append(f"{where}: tanggal salah: {h.get('tanggal')!r}, pakai format 2027-01-31"); continue
        if date.year != int(year): errors.append(f"{where}: {date} bukan tahun {year}")
        if not str(h.get("nama", "")).strip(): errors.append(f"{where}: nama kosong")
        if h.get("jenis") not in ("nasional", "cuti_bersama"): errors.append(f"{where}: jenis harus nasional atau cuti_bersama")
        key = (date, h.get("nama"))
        if key in seen: errors.append(f"{where}: dobel {date} {h.get('nama')}")
        seen.add(key)
    nasional = {h.get("tanggal") for h in d.get("libur", []) if h.get("jenis") == "nasional"}
    for t in TETAP:
        if f"{year}-{t}" not in nasional: errors.append(f"{year}: libur tetap {year}-{t} belum ada")

if errors:
    print("\n".join("SALAH  " + e for e in errors)); sys.exit(1)
for y, d in files.items():
    n = sum(h["jenis"] == "nasional" for h in d["libur"])
    print(f"OK  {y} versi {d['versi']}: {n} libur nasional, {len(d['libur']) - n} cuti bersama")
