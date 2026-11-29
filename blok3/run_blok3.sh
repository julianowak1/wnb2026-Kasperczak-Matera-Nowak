#!/usr/bin/env bash
set -euo pipefail

# Odtworzenie Bloku 3: ekstrakcja sond, mapowanie BLAST, filtrowanie i orientacja nici
# Wymagane pliki wejściowe: DArT_SNP.csv oraz data/ref/genome.fa (RefSeq GCF_001865875.1)

DART_CSV="${1:-DArT_SNP.csv}"
GENOME_FA="${2:-data/ref/genome.fa}"

mkdir -p db

# 1. Ekstrakcja sond do FASTA oraz informacji o SNP
awk -F',' 'NR>=6 && (NR-6)%2==0 { print ">"$1"\n"$2}' "$DART_CSV" > probes.fa
awk -F',' -v OFS='\t' 'NR>=7 && (NR-7)%2==0 { print $1, $11 }' "$DART_CSV" > dart_info_oneline.tsv
diff <(grep '>' probes.fa | tr -d '>') <(cut -f1 dart_info_oneline.tsv)

# 2. Budowa bazy BLAST
makeblastdb -in "$GENOME_FA" -dbtype nucl -out db/genome

# 3. Mapowanie sond
blastn \
  -task blastn \
  -db db/genome \
  -query probes.fa \
  -out blast_raw.tsv \
  -evalue 1e-10 \
  -max_target_seqs 1 \
  -num_threads 4 \
  -outfmt "6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore"

# 4. Filtrowanie, wybór najlepszego trafienia i wyznaczenie nici
awk -F'\t' -v OFS='\t' '$3>=96 && $4>=68' blast_raw.tsv > blast_filtered.tsv
sort -k1,1 -k12,12gr blast_filtered.tsv | awk -F'\t' '!widziane[$1]++' > blast_best.tsv
awk -F'\t' -v OFS='\t' '{ print $0, ($9 < $10 ? "+" : "-") }' blast_best.tsv > dart_blast_filtered.tsv
