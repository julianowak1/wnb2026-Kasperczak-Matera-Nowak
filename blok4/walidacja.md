# Walidacja wyniku VCF — Blok 4 (Kasperczak / Matera)

## 1. Kontrole podstawowe (Punkt 15.1)
- **Liczba wierszy nagłówkowych (`##`):** `4`
- **Liczba wariantów (rekordów SNP):** `1543`
- **Liczba kolumn w wierszach danych:** `103` (9 stałych kolumn VCF + 94 próbki — stała dla wszystkich rekordów)
- **Duplikaty identyfikatorów markerów (`ID`):** `0`

## 2. Kontrola formalna i statystyki `bcftools` (Punkt 15.2)
- **`bcftools view final.vcf > /dev/null`:** plik poprawny formalnie (brak błędów składniowych VCFv4.2; ostrzeżenia dotyczą wyłącznie braku linii `##contig` w nagłówku).
- **Liczba próbek (`number of samples`):** `94`
- **Liczba wariantów (`number of records` / `SNPs`):** `1543` (0 indeli, 0 pozycji wieloallelicznych)
- **Tranzycje / transwersje (`TSTV`):** `971 / 572` — stosunek **Ts/Tv = 1.70** (mieści się w oczekiwanym przedziale 1.5–3.0 dla rzeczywistych danych SNP).

## 3. Kontrola spójności z genomem i Ćwiczenie 4.4 (Punkt 15.3)
| Wariant tabeli | `genom = DArT REF` | `genom = DArT ALT` | `poza {REF, ALT}` | Odsetek spójnych (`REF` lub `ALT`) |
| :--- | :---: | :---: | :---: | :---: |
| `step2_core_rc.tsv` (po korekcie `rc` na nici `-`) | 367 | 338 | 838 | **45.7%** |
| `step1_core.tsv` (przed korektą `rc`) | 404 | 376 | 763 | **50.6%** |

- **Wnioski (Ćwiczenie 4.4):** Zgodnie z oczekiwaniami liczne są zarówno dopasowania `genom = DArT REF` (367), jak i `genom = DArT ALT` (338), ponieważ w raporcie DArT allel referencyjny odnosi się do sekwencji sondy, a nie do złożenia referencyjnego. Porównanie plików przed i po korekcie nici pokazuje, że odsetek spójnych pozycji nie wzrósł po odwróceniu komplementarnym dla nici `-` (spadek z 50.6% do 45.7%), co wynika z faktu, że w tym raporcie DArT zapis polimorfizmów podano już względem nici referencyjnej złożenia.

## 4. Kontrola pozycji i rozkład genotypów — Ćwiczenia 4.1, 4.2 i 4.3
- **Ćwiczenie 4.1 (kompletność `dart_info_split.tsv`):** 0 niekompletnych wierszy (wszystkie 2008 opisów miały format `pozycja:REF>ALT`).
- **Ćwiczenie 4.2 (pozycje poza zakresem dopasowania BLAST):** `poza zakresem: 0` (wszystkie 1543 pozycje genomowe leżą wewnątrz przedziału `[sstart, send]`).
- **Ćwiczenie 4.3 (porównanie `start = NF - nsamp + 1` vs stały `start = 26`):**
  - **Poprawny (`start = NF - nsamp + 1`):** `96784` (`0/0`), `12907` (`0/1`), `76599` (`1/1`), `2462` (`./.`).
  - **Błędny (`start = 26`):** `96784` (`0/0`), `12907` (`0/1`), `76599` (`1/1`), `22555` (`./.`).
  - **Wyjaśnienie:** Błąd nie wywołuje żadnego komunikatu, ponieważ program `awk` bezbłędnie czyta wskazane indeksy kolumn rozdzielonych przecinkiem, lecz w wierszach danych (które mają o 13 pól więcej niż nagłówek przez przecinki dziesiętne wewnątrz liczb w cudzysłowach) odczytuje przesunięte kolumny z metadanymi liczbowymi. Wartości różne od `0` i `1` wpadają do gałęzi `else gt = "./."`, sztucznie zawyżając liczbę braków danych (`22555` zamiast `2462`) i przesuwając genotypy między próbkami.
