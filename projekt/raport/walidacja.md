# Raport walidacji pliku VCF

## 1. Kontrola strukturalna pliku VCFv4.2

- **Liczba wierszy nagłówkowych (`##`):** `4`
- **Liczba wariantów (rekordów SNP):** `1543`
- **Liczba kolumn w wierszach danych:** `[103]` (stała dla wszystkich rekordów: 9 kolumn stałych + 94 próbek)
- **Powtórzone identyfikatory markerów (`ID`):** `0`
- **Niepoprawne zapisy genotypów (spoza `{0/0, 0/1, 1/1, ./.}`):** `0`

## 2. Walidacja formalna (`bcftools view` i `bcftools stats`)

- **`bcftools view final.vcf > /dev/null`:** `POPRAWNY (kod wyjścia 0)`
- **Liczba próbek (`number of samples`):** `94`
- **Liczba SNP (`number of SNPs`):** `1543` (indeli: `0`, pozycji wieloallelicznych: `0`)
- **Stosunek tranzycji do transwersji (`Ts/Tv`):** `1.70`

## 3. Kontrola spójności z genomem referencyjnym (`samtools faidx`)

- **Zgodność z allelem `REF` sondy (`genom == REF`):** `365`
- **Zgodność z allelem `ALT` sondy (`genom == ALT`):** `338`
- **Łącznie spójnych z genomem (`zasada ∈ {REF, ALT}`):** `703 / 1543` (**45.6%**)
- **Pozycje poza zbiorem `{REF, ALT}`:** `840`
