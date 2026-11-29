# Blok 2
Konfiguracja środowiska Mamba (bioinfo_base) na serwerze WCSS, uruchomienie sesji interaktywnej oraz przetworzenie pliku DArT_SNP.csv za pomocą polecenia awk w celu wygenerowania pliku FASTA (probes.fa) zawierającego 2008 sekwencji o długości 69.
Dołączyłam do repozytorium, utworzyłam swojego branch, a w nim swój dziennik oraz blok1. Wysłałam oraz zaakceptowałam pull request
W bloku 1 utworzyliśmy repozytorium, a następnie stworzyliśmy strukturę katalogów. Stworzyliśmy swoje gałęzie i wysłaliśmy Pull Request.
W bloku 2 utworzyliśmy połączenie z serwerem obliczeniowynm oraz środowisko conda, a także wycięliśmy z pliku identyfikatory i sekwencje, tworząc nowy plik. Wyeksportowaliśmy również konfigurację środowiska.

## Blok 4 — Kasperczak / Matera
- Utworzono katalog roboczy `blok4/` na serwerze wraz z dowiązaniami symbolicznymi `results` i `data` oraz środowiskiem `vcf-env` (`gawk`, `samtools`, `bcftools`, `htslib`).
- Przekształcono wyniki mapowania BLAST i macierz obecności alleli DArT do posortowanego pliku `final.vcf` (VCFv4.2, 1543 warianty SNP, 94 próbki) oraz skompresowano go przy użyciu `bgzip` do `final.vcf.gz`.
- Przeprowadzono formalną walidację przy pomocy `bcftools view` i `bcftools stats` (Ts/Tv = 1.70), sprawdzono spójność alleli z genomem referencyjnym (`samtools faidx`) oraz wykonano ćwiczenia 4.1–4.4, dokumentując wyniki w `blok4/walidacja.md` i skrypcie odtwarzającym `blok4/do_vcf.sh`.

## Blok 5 — Kasperczak / Matera
- Utworzono środowisko `snakemake-env` (`snakemake-minimal`, `graphviz`) i zweryfikowano pierwsze reguły szkieletu potoku w katalogu `projekt/` (`workflow/Snakefile`, `config/config.yaml`, `workflow/envs/`) w trybie próbnym (`snakemake -n -p`).
- Wygenerowano grafy zależności (`reguly.png` oraz `dag.png`) i potwierdzono niezależność reguł `extract_probes` oraz `makeblastdb` (Ćwiczenie 5.2).
- Ustalono podział dalszych reguł projektu zaliczeniowego w zakładce Issues na GitHubie (Kasperczak / Matera: reguły konwersji genotypów, sortowania i generowania `final.vcf.gz` oraz raport walidacji; Nowak: reguły filtrowania BLAST i ekstraktowania wariantów) oraz wybrano rozszerzenie własne projektu.
