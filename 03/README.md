> :white_check_mark: *Jeśli będziesz mieć problem z rozwiązaniem tego zadania, napisz bezpośrednio do swojego mentora na Slacku (dotyczy [mentee](https://devmentor.pl/mentoring/)) lub poproś o pomoc na ogólnodostępnej i bezpłatnej [społeczności na Discordzie](https://devmentor.pl/discord). Pamiętaj, aby treść Twojego wpisu spełniała [odpowiednie kryteria](https://devmentor.pl/jak-prosic-o-pomoc/).*

&nbsp;

# `#03` Budżet tokenów dla partii dokumentów

Przygotowujesz partię dokumentów firmy do wysłania do modelu językowego. Zanim zapłacisz za wywołania API, musisz oszacować liczbę tokenów, przyciąć zbyt długie teksty i policzyć przewidywany koszt.

W prawdziwym projekcie liczysz tokeny biblioteką `tiktoken`. Tutaj w `starter.py` dostajesz gotową, uproszczoną funkcję `count_tokens(text)`: **1 słowo (fragment tekstu oddzielony białymi znakami) = 1 token**. Dzięki temu wyniki są identyczne u każdego i nie zależą od pobierania słowników tokenizera. Liczysz więc na tej funkcji, a w prawdziwym projekcie podmienisz ją na `tiktoken`.

Dane znajdziesz w pliku `data/documents.json`. To lista dokumentów, a każdy ma pola:

- `id` – identyfikator dokumentu (`STRING`),
- `type` – typ dokumentu: `invoice`, `contract` albo `report` (`STRING`),
- `text` – treść dokumentu (`STRING`).

Stałe w `starter.py`:

- `MAX_DOCUMENT_TOKENS = 30` – maksymalna liczba tokenów jednego dokumentu wysyłanego do modelu,
- `OUTPUT_TOKENS_PER_DOCUMENT = 50` – zarezerwowana (założona) liczba tokenów odpowiedzi dla każdego dokumentu,
- `INPUT_PRICE_PER_1K = 2.0` – cena za 1000 tokenów wejściowych (`USD`, wartość umowna),
- `OUTPUT_PRICE_PER_1K = 6.0` – cena za 1000 tokenów wyjściowych (`USD`, wartość umowna).

Zasady:

- dokument mieści się w limicie, gdy ma **nie więcej niż** `MAX_DOCUMENT_TOKENS` tokenów (dokładnie 30 tokenów oznacza „mieści się”),
- strategia `head` zostawia pierwsze `MAX_DOCUMENT_TOKENS` tokenów (słów) dokumentu, który przekracza limit; dokumenty mieszczące się w limicie zostają bez zmian,
- strategia `head_tail` zostawia pierwszą połowę limitu tokenów z początku i drugą połowę z końca dokumentu (przy limicie 30: 15 pierwszych i 15 ostatnich słów),
- koszt = tokeny wejściowe / 1000 × cena wejścia + tokeny wyjściowe / 1000 × cena wyjścia; tokeny wyjściowe liczysz jako `OUTPUT_TOKENS_PER_DOCUMENT` dla **każdego** dokumentu z partii.

Twoje zadania:

1. Policz łączną liczbę tokenów wszystkich dokumentów przed przycinaniem.
2. Podaj listę `id` dokumentów (w kolejności z pliku), które przekraczają `MAX_DOCUMENT_TOKENS`.
3. Przytnij dokumenty strategią `head` i podaj łączną liczbę tokenów całej partii po przycięciu.
4. Policz przewidywany koszt całej partii (w `USD`, zaokrąglony do 2 miejsc) dla tekstów po przycięciu strategią `head`.
5. Przytnij dokument `DOC-004` strategią `head_tail` i podaj pierwsze słowo drugiej części (z końca dokumentu), dokładnie tak jak występuje w tekście (razem z interpunkcją).

**Podpowiedź:**  
Zajrzyj do slajdów z sekcji „Przycinanie tekstu do limitu tokenów”, „Porównanie: sam początek czy początek i koniec” oraz „Wzór na koszt wywołania API”. Do pracy na słowach przydadzą się metody `split()` i `join()` oraz wycinanie list (`slicing`), w tym wycinanie od końca listy.

&nbsp;

**Prawidłowe odpowiedzi:**

- **Ad 1:** `208`
- **Ad 2:** `DOC-002`, `DOC-004`, `DOC-006`
- **Ad 3:** `151`
- **Ad 4:** `2.10` USD
- **Ad 5:** `year.`

&nbsp;
> :no_entry: *Jeśli nie posiadasz materiałów do tego zadania tj. **PDF, projekt + Code Review**, znajdziesz je na stronie [devmentor.pl](https://devmentor.pl/workshop-python-ai-m1)*

> :arrow_left: [*poprzednie zadanie*](./../02) | [*następne zadanie*](./../04) :arrow_right:
