# Blok 2
Konfiguracja środowiska Mamba (bioinfo_base) na serwerze WCSS, uruchomienie sesji interaktywnej oraz przetworzenie pliku DArT_SNP.csv za pomocą polecenia awk w celu wygenerowania pliku FASTA (probes.fa) zawierającego 2008 sekwencji o długości 69.
Dołączyłam do repozytorium, utworzyłam swojego branch, a w nim swój dziennik oraz blok1. Wysłałam oraz zaakceptowałam pull request
W bloku 1 utworzyliśmy repozytorium, a następnie stworzyliśmy strukturę katalogów. Stworzyliśmy swoje gałęzie i wysłaliśmy Pull Request.
W bloku 2 utworzyliśmy połączenie z serwerem obliczeniowynm oraz środowisko conda, a także wycięliśmy z pliku identyfikatory i sekwencje, tworząc nowy plik. Wyeksportowaliśmy również konfigurację środowiska.

## Blok 3 — Kasperczak / Matera
- Pobrano i zindeksowano genom referencyjny *Lupinus angustifolius* odmiana Tanjil (RefSeq `GCF_001865875.1`, 13 573 sekwencje) przy użyciu `makeblastdb`.
- Wyekstrahowano 2008 sond o długości 69 nt do pliku `probes.fa` oraz metadane polimorfizmów do `dart_info_oneline.tsv`, potwierdzając spójność identyfikatorów (`diff`).
- Przeprowadzono mapowanie `blastn` (`-evalue 1e-10 -max_target_seqs 1`), przefiltrowano trafienia (`pident >= 96`, `length >= 68`), wybrano najlepsze dopasowania po `bitscore` oraz wyznaczono orientację nici (`810` `+` oraz `733` `-`) w pliku `dart_blast_filtered.tsv` (1543 markery).
- Przygotowano skrypt odtwarzający `blok3/run_blok3.sh` oraz zestawienie statystyk wraz z analizą progów identyczności (Ćwiczenie 3.3) w `blok3/statystyki.md`.
