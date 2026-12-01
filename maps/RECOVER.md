# Recovering the large map files

Three map files were too big for GitHub's web upload (25 MB limit), so they
are stored here gzipped — 09 as one `.gz`, wards and roads split into 20 MB
chunks. The recovery is lossless: the restored files are byte-identical to
the originals (check with the MD5s below).

## Download

From the `maps/` folder on GitHub, download the file(s) you need — or fetch
them with `curl`, e.g.:

```sh
curl -L -O https://raw.githubusercontent.com/surs-sdl/bujhne-kura/main/maps/09-nepal-constituencies.json.gz
```

## 09 — constituencies (pointed)

```sh
gunzip 09-nepal-constituencies.json.gz
# restored: 09-nepal-constituencies.json (27,544,667 bytes, 165 federal constituencies)
md5sum 09-nepal-constituencies.json
# expect: 1e51438abb4e7cfc8200f4dba666c9da
```

## 06 — wards (2 chunks)

```sh
cat 06-nepal-wards.json.gz.part* > 06-nepal-wards.json.gz
gunzip 06-nepal-wards.json.gz
# restored: 06-nepal-wards.json (106,005,137 bytes, 6,742 wards)
md5sum 06-nepal-wards.json
# expect: bad22c98fe992aa019d069b05bcd8bfc
```

## 08 — roads (6 chunks)

```sh
cat 08-nepal-roads.json.gz.part* > 08-nepal-roads.json.gz
gunzip 08-nepal-roads.json.gz
# restored: 08-nepal-roads.json (687,774,389 bytes)
md5sum 08-nepal-roads.json
# expect: cbb4e9eddc2ef643aaad4b822865a18c
```

## Notes

- The `cat` glob must expand in numeric order (`.part00`, `.part01`, …) —
  the shell does this by default. Do not rename the parts.
- `09-nepal-constituencies-original.json` (old border) and
  `world-countries.json` (subyfly TopoJSON, old pre-2020 border) were
  deliberately NOT backed up — the pointed files replace them.
