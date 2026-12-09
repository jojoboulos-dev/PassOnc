"""Resolve gene symbols / cytoband strings to ideogram records (GRCh38).

Record: {"sym": label, "c": chrom, "b": band, "s": bpStart, "e": bpEnd}
Positions come from Ensembl 110 gene coordinates; bands from the 850-band
NCBI/UCSC ideogram table. Both are vendored under tools/assets.
"""
import json, os, re, bisect

_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
BANDS = json.load(open(os.path.join(_D, 'cytobands.json')))
GENES = json.load(open(os.path.join(_D, 'genes.json')))
ALIAS = {
    'WHSC1': 'NSD2', 'MLL': 'KMT2A', 'MLL2': 'KMT2D', 'C11orf95': 'ZFTA',
    'RELA': 'RELA', 'MKL1': 'MRTFA', 'MLLT4': 'AFDN', 'FAM22': 'NUTM2A',
    'H3F3A': 'H3-3A', 'H3F3B': 'H3-3B', 'HIST1H3B': 'H3C2', 'HIST1H3C': 'H3C3',
    'SEPT9': 'SEPTIN9', 'SEPT6': 'SEPTIN6', 'WTX': 'AMER1', 'FAM46C': 'TENT5C',
    'PARK2': 'PRKN', 'MLLT2': 'AFF1', 'ENL': 'MLLT1', 'AF9': 'MLLT3',
    'TCF3': 'TCF3', 'E2A': 'TCF3', 'TEL': 'ETV6', 'AML1': 'RUNX1',
    'ETO': 'RUNX1T1', 'CBP': 'CREBBP', 'P300': 'EP300', 'MYST3': 'KAT6A',
}

# Genes in the pseudoautosomal regions, or where the Ensembl cache picks the
# less useful of two identical copies.
OVERRIDE = {
    'CRLF2': ('X', 1190490, 1212723),
    'P2RY8': ('X', 1462581, 1537178),
}

def band_of(chrom, pos):
    for b, s, e, _st in BANDS.get(chrom, []):
        if s <= pos <= e:
            return b
    return None

def band_range(chrom, band):
    """Return (start, end) bp for a band label such as 'q22.12' or 'q22'."""
    rows = BANDS.get(chrom, [])
    exact = [r for r in rows if r[0] == band]
    if exact:
        return exact[0][1], exact[0][2]
    pref = [r for r in rows if r[0].startswith(band)]
    if pref:
        return min(r[1] for r in pref), max(r[2] for r in pref)
    return None

_LOCUS = re.compile(r'^(\d{1,2}|X|Y)([pq][\d.]*)$')

def resolve(token):
    """token = gene symbol, or a locus like '21q22.12', optionally 'SYM@locus'."""
    token = token.strip()
    label = token
    m = _LOCUS.match(token)
    if m:
        chrom, band = m.group(1), m.group(2)
        rng = band_range(chrom, band)
        if not rng:
            return None
        return {'sym': token, 'c': chrom, 'b': band, 's': rng[0], 'e': rng[1]}
    sym = ALIAS.get(token, token)
    g = OVERRIDE.get(sym) or GENES.get(sym)
    if not g:
        return None
    chrom, s, e = g
    return {'sym': label, 'c': chrom, 'b': band_of(chrom, (s + e) // 2), 's': s, 'e': e}

def locus_text(recs):
    """Human-readable locus line: 'ETV6 12p13.2 · RUNX1 21q22.12'."""
    return ' · '.join(f"{r['sym']} {r['c']}{r['b']}" for r in recs if r['b'])

def chrom_table():
    """Compact band table for the app: {chr: [[band, start, end, stain], ...]}."""
    return BANDS
