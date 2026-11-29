# Statystyki mapowania sond DArT (Blok 3)

**Genom referencyjny:** *Lupinus angustifolius* odmiana Tanjil (RefSeq: `GCF_001865875.1`, złożenie `LupAngTanjil_v1.0`, 13 573 sekwencje: 20 chromosomów + 13 553 scaffoldy).

## Podsumowanie etapów przetwarzania

| Etap | Liczba wierszy / rekordów | Liczba unikalnych sond | Uwagi |
| :--- | :---: | :---: | :--- |
| Sondy wejściowe (`probes.fa`) | 4016 (FASTA) | 2008 | Długość każdej sondy: 69 nt |
| Surowe trafienia BLAST (`blast_raw.tsv`) | 2306 | 1984 | `-task blastn -evalue 1e-10 -max_target_seqs 1` |
| Trafienia po filtrze jakości (`blast_filtered.tsv`) | 1616 | 1543 | Kryterium: `pident >= 96` i `length >= 68` |
| Najlepsze trafienia (`dart_blast_filtered.tsv`) | 1543 | 1543 | Wybór najwyższego `bitscore` + kolumna orientacji nici |

## Rozkład orientacji nici (`dart_blast_filtered.tsv`)

| Orientacja nici | Liczba sond | Udział procentowy |
| :---: | :---: | :---: |
| `+` (`sstart < send`) | 810 | 52,49% |
| `-` (`sstart > send`) | 733 | 47,51% |
| **Razem** | **1543** | **100%** |

## Ćwiczenie 3.3 — wpływ progu identyczności (`pident`) przy `length >= 68`

| Próg `pident` | Liczba trafień (wierszy) | Liczba unikalnych sond |
| :---: | :---: | :---: |
| `>= 90%` | 1665 | 1551 |
| `>= 96%` | 1616 | 1543 |
| `>= 99%` | 774 | 752 |

**Uzasadnienie wyboru progu 96%:** Sonda DArTseq ma 69 nukleotydów i zawiera w środku analizowany polimorfizm SNP (1 niezgodność wynika już z samego alternatywnego allelu względem genomu referencyjnego). Próg `pident >= 96%` przy długości dopasowania `>= 68 nt` dopuszcza maksymalnie dwie niezgodności na całej długości sondy (np. badany SNP oraz jeden dodatkowy wariant lub błąd sekwencjonowania). Obniżenie progu do 90% (do 7 niezgodności) grozi włączeniem niespecyficznych trafień w regiony paralogiczne po duplikacji genomu łubinu, natomiast zaostrzenie do 99% (0 niezgodności) odrzuca ponad połowę sond (spadek z 1543 do 752), w tym sondy niosące allel alternatywny względem referencji.

## Ćwiczenie 3.2 — uzasadnienie kontroli zgodności identyfikatorów

Kontrola `diff` między nagłówkami `probes.fa` a pierwszą kolumną `dart_info_oneline.tsv` jest konieczna, ponieważ oba pliki powstają z osobnych przebiegów `awk` po parzystych i nieparzystych wierszach pliku `DArT_SNP.csv`. Gdyby w pliku źródłowym brakowało jednego wiersza pary lub wystąpiło przesunięcie wierszy nagłówkowych, współrzędne genomowe z BLAST zostałyby połączone w Bloku 4 z opisem SNP zupełnie innego markera.
