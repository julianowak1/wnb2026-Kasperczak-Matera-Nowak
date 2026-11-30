import csv

with open(snakemake.input.tsv, "r", encoding="utf-8") as plik:
    czytnik = csv.reader(plik, delimiter="\t")
    naglowek = next(czytnik)
    nazwy_probek = naglowek[6:]
    wiersze = [w for w in czytnik if w]

wiersze.sort(key=lambda w: (w[1], int(w[2])))

widziane_id = set()
unikalne = []
for w in wiersze:
    if w[0] not in widziane_id:
        widziane_id.add(w[0])
        unikalne.append(w)

with open(snakemake.output.vcf, "w", encoding="utf-8", newline="") as out:
    out.write("##fileformat=VCFv4.2\n")
    out.write("##source=DArTseq-BLAST-Snakemake\n")
    out.write('##INFO=<ID=STRAND,Number=1,Type=String,Description="Orientacja dopasowania BLAST">\n')
    out.write('##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">\n')
    kolumny = ["#CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO", "FORMAT"] + nazwy_probek
    out.write("\t".join(kolumny) + "\n")
    for w in unikalne:
        marker_id, chrom, pos, strand, ref_dart, alt_dart = w[:6]
        genotypy = w[6:]
        rekord = [chrom, pos, marker_id, ref_dart, alt_dart, ".", "PASS", f"STRAND={strand}", "GT"] + genotypy
        out.write("\t".join(rekord) + "\n")
