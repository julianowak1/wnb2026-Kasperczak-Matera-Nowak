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
git clone https://github.com/julianowak1/wnb2026-Kasperczak-Matera-Nowak
cd wnb2026-Kasperczak-Matera-Nowak/projekt
# umieść plik DArT_SNP.csv w data/dart/DArT_SNP.csv oraz przygotuj data/ref/genome.fa 
conda activate snakemake-env
snakemake -n
snakemake --cores 4
```

## 4. Schemat potoku
Schemat potoku został wygenerowany poleceniem `snakemake -s workflow/Snakefile --rulegraph` i zapisany w pliku `raport/reguly.png`. Pokazuje on pełny graf zależności reguł od ekstrakcji sond i przygotowania bazy BLAST, przez filtrowanie dopasowań, korektę orientacji nici i wyznaczenie pozycji SNP, aż po generowanie końcowego pliku VCF (`etap7_vcf`), raportów walidacyjnych (`etap8_walidacja`) oraz regułę docelową `all`.

![Schemat reguł potoku Snakemake](raport/reguly.png)
## 5. Tabela liczb
| Etap / metryka | Wartość |
| :--- | :---: |
| Surowe trafienia `blastn` (`blast_raw.tsv`) | 2306 linii |
| Markery po filtrowaniu, wyborze najlepszego trafienia i korekcie nici (`etap3.tsv`) | 1543 rekordy (1544 linii z nagłówkiem) |
| Tabela genotypów po konwersji DArT (`etap4.tsv`) | 1548 wierszy danych (1549 linii z nagłówkiem) |
| Orientacja nici `+` (`etap3.tsv`) | 810 |
| Orientacja nici `-` (`etap3.tsv`) | 733 |
| Wynik końcowy (`results/04_vcf/final.vcf`) | 1543 warianty SNP |

# 6. Wyniki walidacji 
# Kontrole podstawowe

Liczba wierszy nagłówkowych: 4; liczba wariantów: 1543; unikalna liczba kolumn: 103; liczba powtórzonych markerów (ID): 0.

### Kontrola narzędziem `bcftools`

`bcftools view final.vcf > /dev/null`: plik poprawny formalnie; number of samples: 94; number of records / number of SNPs: 1543; no-ALTs / MNPs / indels / others / multiallelic sites: 0; Ts/Tv: 1.70.

# Kontrola spójności z genomem
* `genom = DArT REF`: 367
* `genom = DArT ALT`: 338
* `poza {REF,ALT}`: 838 (54.3%)
* `spójnych (REF lub ALT)`: 45.7%

Wniosek: Udział poza {REF, ALT} wynosi 54.3% (838 wierszy), co według kryteriów kontroli sugeruje możliwy błąd pozycji lub korekty nici minus / różnice w danych i wymaga weryfikacji.


## 7. Opis rozszerzenia

Zaimplementowano regułę `etap8_walidacja` (`workflow/scripts/etap8_walidacja.py`), która generuje `raport/statystyki.md` (liczby na etapach potoku oraz rozkład wariantów SNP na kontigach/chromosomach) oraz `raport/walidacja.md` (walidacja VCFv4.2, `bcftools view`, `Ts/Tv` = `1.70` oraz kontrola spójności z genomem referencyjnym przez `samtools faidx`).

Rozszerzenie pozwala szybko ocenić kompletność przejścia markerów przez kolejne etapy, zobaczyć rozkład wariantów na kontigach/chromosomach oraz wykryć rozbieżności względem genomu referencyjnego — w tym przypadku w zbiorze `{REF, ALT}` zgodność wyniosła `703 / 1543`, czyli `45.6%` (`365` zgodnych z `REF`, `338` z `ALT`, a `840` poza `{REF, ALT}`), co wskazuje obszary wymagające dalszej weryfikacji.

# 8. Decyzje analityczne

Progi dopasowań: W `config/config.yaml` przyjęto `blast_evalue: 1e-10`, minimalną tożsamość `min_pident: 96.0` oraz minimalną długość dopasowania `min_aln_len: 68` dla sond DArT, aby odrzucać słabe i niepełne trafienia i zostawić te bardzo pewne.
Wielokrotne mapowania i wybór trafień: W konfiguracji ustawiono `blast_max_target_seqs: 1`, co pozwala przypisać każdemu markerowi pojedyncze, najbardziej wiarygodne dopasowanie zamiast powielać ten sam rekord w wielu miejscach, przy jednoczesnej świadomości ryzyka w regionach powtarzalnych.
Sekwencje referencyjne i współrzędne: Mapowanie sond wykonywane jest na `data/ref/genome.fa` (`sseqid`, `sstart`, `send`), a następnie łączone z danymi o SNP i macierzą genotypową DArT (zgodnie z układem kolumn i wierszy z `config/config.yaml`) w kolejnych krokach (`etap3` oraz `etap4` w `scripts/etap4.py`), z uwzględnieniem orientacji nici przy przypisywaniu pozycji i alleli.


# 9. Podział pracy
Julia Nowak - etapy 3-6 
Daria Kasperczak-Matera - etapy 7-8 + rozszerzenie
