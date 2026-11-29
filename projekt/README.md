# 1. Opis zadania
W projekcie przetwarzamy dane genotypowe z DArT oraz wyniki dopasowania sekwencji do genomu referencyjnego. Najpierw wybieramy najlepsze dopasowania markerów do genomu, wyznaczamy dokładną pozycję SNP i poprawiamy zapis alleli dla nici odwrotnej, a następnie zamieniamy genotypy na standardowy zapis VCF. Całość jest spięta w potok Snakemake, którego końcowym celem jest wygenerowanie pliku VCF.
 # 2. Dane wejściowe
 Plik DArT: `data/dart/DArT_SNP.csv`
 Numer złożenia genomu: GCA_001865875.1
 Polecenia pobrania: 1. Utworzenie i aktywacja środowiska z narzędziami Entrez Direct oraz pobranie archiwum genomu z NCBI na podstawie numeru z pliku `bio_ids.txt`:
 ```bash
```bash
mkdir -p data/dart data/ref
mamba env create -f edirect-env.yml
mamba activate edirect-env

esearch -db assembly -query GCA_001865875.1 < /dev/null \
  | efetch -format docsum \
  | xtract -pattern DocumentSummary -element FtpPath_GenBank \
  | xargs -n 1 sh -c 'wget "$0"/*_genomic.fna.gz'

gunzip -c GCA_001865875.1*_genomic.fna.gz > data/ref/genome.fa
```
# 3. Instrukcja uruchomienia
Szacowany łączny czas wykonania potoku ok. 5–15 minut.

```bash
git clone 
cd wnb2026-Kasperczak-Matera-Nowak/projekt
# umieść plik DArT_SNP.csv w data/dart/DArT_SNP.csv oraz przygotuj data/ref/genome.fa 
conda activate snakemake-env
snakemake -n
snakemake --cores 4
```

# 4. 

# 5. 
# tabela liczb 

| Etap / metryka | Wartość |
| :--- | :---: |
| Surowe trafienia `blastn` (`blast_raw.tsv`) | 2306 linii |
| Markery po filtrowaniu, wyborze najlepszego trafienia i korekcie nici (`etap3.tsv`) | 1543 rekordy (1544 linii z nagłówkiem) |
| Tabela genotypów po konwersji DArT (`etap4.tsv`) | 1548 wierszy danych (1549 linii z nagłówkiem) |
| Orientacja nici `+` (`etap3.tsv`) | 810 |
| Orientacja nici `-` (`etap3.tsv`) | 733 |
| Wynik końcowy | dp uzupełnienia |

# 6. Wyniki walidacji 

# 7. Opis rozszerzenie - do uzupełbnienia

# 8. Decyzje analityczne

# 9. Podział pracy
Julia Nowak - etapy 1-6 
Daria Kasperczak-Matera - etapy 7-8 + rozszerzenie
