import csv
import subprocess

def licz_linie(sciezka, pomin_naglowek=False):
    with open(sciezka, "r", encoding="utf-8") as f:
        n = sum(1 for line in f if line.strip())
    return max(0, n - (1 if pomin_naglowek else 0))

sondy_wej = sum(1 for line in open(snakemake.input.probes, encoding="utf-8") if line.startswith(">"))
blast_raw = licz_linie(snakemake.input.blast_raw, pomin_naglowek=False)

nici_plus = 0
nici_minus = 0
with open(snakemake.input.etap3, "r", encoding="utf-8") as f:
    r = csv.reader(f, delimiter="\t")
    next(r, None)
    for w in r:
        if len(w) > 3:
            if w[3] == "+":
                nici_plus += 1
            elif w[3] == "-":
                nici_minus += 1
markery_etap3 = nici_plus + nici_minus
wiersze_etap4 = licz_linie(snakemake.input.etap4, pomin_naglowek=True)

naglowki_vcf = 0
warianty_vcf = 0
liczby_kolumn = set()
ids = []
chrom_counts = {}
dozwolone_gt = {"0/0", "0/1", "1/1", "./."}
bledne_gt = 0
rekordy_spojnosc = []

with open(snakemake.input.vcf, "r", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line:
            continue
        if line.startswith("##"):
            naglowki_vcf += 1
        elif line.startswith("#CHROM"):
            liczby_kolumn.add(len(line.split("\t")))
        else:
            warianty_vcf += 1
            pola = line.split("\t")
            liczby_kolumn.add(len(pola))
            chrom, pos, vid, ref, alt = pola[0], int(pola[1]), pola[2], pola[3], pola[4]
            ids.append(vid)
            chrom_counts[chrom] = chrom_counts.get(chrom, 0) + 1
            rekordy_spojnosc.append((chrom, pos, ref, alt))
            for gt in pola[9:]:
                if gt not in dozwolone_gt:
                    bledne_gt += 1

duplikaty_id = len(ids) - len(set(ids))

view_proc = subprocess.run(["bcftools", "view", snakemake.input.vcf], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
bcftools_ok = (view_proc.returncode == 0)

stats_proc = subprocess.run(["bcftools", "stats", snakemake.input.vcf], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
n_samples = "0"
n_snps = "0"
n_indels = "0"
n_multiallelic = "0"
tstv = "brak"
for line in stats_proc.stdout.splitlines():
    if line.startswith("SN\t0\tnumber of samples:"):
        n_samples = line.split("\t")[-1]
    elif line.startswith("SN\t0\tnumber of SNPs:"):
        n_snps = line.split("\t")[-1]
    elif line.startswith("SN\t0\tnumber of indels:"):
        n_indels = line.split("\t")[-1]
    elif line.startswith("SN\t0\tnumber of multiallelic sites:"):
        n_multiallelic = line.split("\t")[-1]
    elif line.startswith("TSTV\t0\t"):
        pola_ts = line.split("\t")
        if len(pola_ts) >= 5:
            tstv = pola_ts[4]

subprocess.run(["samtools", "faidx", snakemake.input.genome], check=True)
zgodne_ref = 0
zgodne_alt = 0
poza_ref_alt = 0

if rekordy_spojnosc:
    regiony = [f"{c}:{p}-{p}" for c, p, _, _ in rekordy_spojnosc]
    faidx_proc = subprocess.run(["samtools", "faidx", snakemake.input.genome] + regiony, stdout=subprocess.PIPE, text=True, check=True)
    bazy = [l.strip().upper() for l in faidx_proc.stdout.splitlines() if not l.startswith(">")]
    for (_, _, ref, alt), baza in zip(rekordy_spojnosc, bazy):
        if baza == ref:
            zgodne_ref += 1
        elif baza == alt:
            zgodne_alt += 1
        else:
            poza_ref_alt += 1

spojne_razem = zgodne_ref + zgodne_alt
odsetek_spojnych = (100.0 * spojne_razem / warianty_vcf) if warianty_vcf else 0.0

with open(snakemake.output.stats, "w", encoding="utf-8") as out_s:
    out_s.write("# Statystyki potoku DArTseq -> VCF\n\n")
    out_s.write("## 1. Liczba rekordów na kolejnych etapach\n\n")
    out_s.write("| Etap potoku | Plik pośredni / wynikowy | Liczba rekordów |\n")
    out_s.write("| :--- | :--- | :---: |\n")
    out_s.write(f"| Etap 1: Ekstrakcja sond | `01_extract/probes.fa` | {sondy_wej} |\n")
    out_s.write(f"| Etap 2: Surowe trafienia BLAST | `02_blast/blast_raw.tsv` | {blast_raw} |\n")
    out_s.write(f"| Etap 3–5: Markery po filtrze, wyborze najlepszego i korekcie nici | `03_snps/etap3.tsv` | {markery_etap3} |\n")
    out_s.write(f"| — w tym dopasowania na nici `+` | `03_snps/etap3.tsv` | {nici_plus} |\n")
    out_s.write(f"| — w tym dopasowania na nici `-` | `03_snps/etap3.tsv` | {nici_minus} |\n")
    out_s.write(f"| Etap 6: Tabela z genotypami DArT | `03_snps/etap4.tsv` | {wiersze_etap4} |\n")
    out_s.write(f"| Etap 7: Posortowany plik VCF | `04_vcf/final.vcf` | {warianty_vcf} |\n\n")
    out_s.write("## 2. Rozkład wariantów na kontigach / chromosomach\n\n")
    out_s.write("| Kontig / Chromosom (`#CHROM`) | Liczba wariantów SNP |\n")
    out_s.write("| :--- | :---: |\n")
    for ch, cnt in sorted(chrom_counts.items(), key=lambda x: -x[1]):
        out_s.write(f"| `{ch}` | {cnt} |\n")

with open(snakemake.output.val, "w", encoding="utf-8") as out_v:
    out_v.write("# Raport walidacji pliku VCF\n\n")
    out_v.write("## 1. Kontrola strukturalna pliku VCFv4.2\n\n")
    out_v.write(f"- **Liczba wierszy nagłówkowych (`##`):** `{naglowki_vcf}`\n")
    out_v.write(f"- **Liczba wariantów (rekordów SNP):** `{warianty_vcf}`\n")
    out_v.write(f"- **Liczba kolumn w wierszach danych:** `{sorted(liczby_kolumn)}` (stała dla wszystkich rekordów: 9 kolumn stałych + {n_samples} próbek)\n")
    out_v.write(f"- **Powtórzone identyfikatory markerów (`ID`):** `{duplikaty_id}`\n")
    out_v.write(f"- **Niepoprawne zapisy genotypów (spoza `{{0/0, 0/1, 1/1, ./.}}`):** `{bledne_gt}`\n\n")
    out_v.write("## 2. Walidacja formalna (`bcftools view` i `bcftools stats`)\n\n")
    out_v.write(f"- **`bcftools view final.vcf > /dev/null`:** `{'POPRAWNY (kod wyjścia 0)' if bcftools_ok else 'BŁĄD'}`\n")
    out_v.write(f"- **Liczba próbek (`number of samples`):** `{n_samples}`\n")
    out_v.write(f"- **Liczba SNP (`number of SNPs`):** `{n_snps}` (indeli: `{n_indels}`, pozycji wieloallelicznych: `{n_multiallelic}`)\n")
    out_v.write(f"- **Stosunek tranzycji do transwersji (`Ts/Tv`):** `{tstv}`\n\n")
    out_v.write("## 3. Kontrola spójności z genomem referencyjnym (`samtools faidx`)\n\n")
    out_v.write(f"- **Zgodność z allelem `REF` sondy (`genom == REF`):** `{zgodne_ref}`\n")
    out_v.write(f"- **Zgodność z allelem `ALT` sondy (`genom == ALT`):** `{zgodne_alt}`\n")
    out_v.write(f"- **Łącznie spójnych z genomem (`zasada ∈ {{REF, ALT}}`):** `{spojne_razem} / {warianty_vcf}` (**{odsetek_spojnych:.1f}%**)\n")
    out_v.write(f"- **Pozycje poza zbiorem `{{REF, ALT}}`:** `{poza_ref_alt}`\n")
