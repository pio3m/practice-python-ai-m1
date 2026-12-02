> :white_check_mark: *Jeśli będziesz mieć problem z rozwiązaniem tego zadania, napisz bezpośrednio do swojego mentora na Slacku (dotyczy [mentee](https://devmentor.pl/mentoring/)) lub poproś o pomoc na ogólnodostępnej i bezpłatnej [społeczności na Discordzie](https://devmentor.pl/discord). Pamiętaj, aby treść Twojego wpisu spełniała [odpowiednie kryteria](https://devmentor.pl/jak-prosic-o-pomoc/).*

&nbsp;

# `#02` Szablony promptów dla faktur i umów z wersjonowaniem

W Document Assistant prompty nie mogą być sklejane „na żywo” w losowych miejscach kodu. W tym zadaniu zbudujesz mały system szablonów promptów z wersjami oraz osobne miejsce na konfigurację i sekrety (`config.py` + `.env`).

Pracuj w pliku `starter.py`. Plik `.env.example` jest wzorem konfiguracji, a lokalny plik `.env` utworzysz sam na jego podstawie.

**Szablony, które mają trafić do rejestru** (nazwa, wersja, treść):

- `invoice_summary`, wersja `v1`:  
  `Streść fakturę {invoice_id} w 2 zdaniach.` + pusta linia + `{document}`
- `invoice_summary`, wersja `v2`:  
  `Streść fakturę {invoice_id} w 2 zdaniach. Podaj kwotę brutto i termin płatności.` + pusta linia + `{document}` + pusta linia + `Odpowiedz w formacie JSON: {"amount": <liczba>, "due_date": <data>}`
- `contract_review`, wersja `v1`:  
  `Wskaż ryzyka w umowie {contract_id} dla strony: {party}.` + pusta linia + `{document}`

Elementy w nawiasach klamrowych bez cudzysłowów (`{invoice_id}`, `{document}`, `{contract_id}`, `{party}`) to parametry. Fragment `{"amount": <liczba>, "due_date": <data>}` w `v2` to zwykły tekst. Po renderowaniu ma pozostać w wyniku dokładnie w tej postaci.

**Konfiguracja (`.env.example`):**

- `OPENAI_API_KEY`: klucz API (`str`), wymagany,
- `DEFAULT_MODEL`: nazwa modelu (`str`), domyślnie `gpt-4o-mini`,
- `REQUEST_TIMEOUT`: limit czasu zapytania w sekundach (`int`), domyślnie `30`,
- `PROMPT_VERSION`: domyślna wersja promptu (`str`), domyślnie `v2`.

Twoim zadaniem jest:

- Zaimplementuj klasę `DocumentPromptTemplate` z polami `name`, `version`, `template` oraz metodą `render(**params)`, która zwraca gotowy tekst promptu.
- Gdy do `render` nie przekażesz któregoś wymaganego parametru, metoda ma rzucić `ValueError`. Komunikat musi zawierać nazwy wszystkich brakujących parametrów (np. `party, document`), a nie tylko pierwszego z nich.
- Dodatkowe, nieużywane parametry przekazane do `render` mają być ignorowane.
- Utwórz rejestr szablonów z trzema pozycjami opisanymi wyżej. Rejestr ma obsługiwać wiele wersji tego samego szablonu.
- Napisz funkcję `get_prompt(name, version=None)`, która zwraca obiekt `DocumentPromptTemplate`. Dla `version=None` zwraca najnowszą wersję (najwyższy numer). Dla nieistniejącej nazwy lub wersji rzuca `KeyError` z czytelnym komunikatem.
- Napisz funkcję `load_config()`, która wczytuje zmienne z pliku `.env` i zwraca konfigurację z czterema wartościami z listy wyżej (`REQUEST_TIMEOUT` jako `int`). Gdy brakuje `OPENAI_API_KEY`, funkcja ma rzucić `RuntimeError`. Komunikat błędu nie może zawierać wartości klucza.
- Skopiuj `.env.example` do `.env`, wpisz w nim dowolny testowy klucz i upewnij się, że `.env` nie trafia do historii gita.
- W bloku `if __name__ == "__main__":` pokaż działanie: wyrenderuj `invoice_summary` w wersji `v1` i `v2` dla tych samych parametrów, wyrenderuj `contract_review`, wywołaj `render` z brakującymi parametrami (złap błąd i wypisz komunikat) oraz wypisz konfigurację bez pełnego klucza API (np. tylko ostatnie 4 znaki).

**Podpowiedź:**  
Do wczytania `.env` użyj biblioteki `python-dotenv` (funkcja `load_dotenv`) i `os.getenv`. Zobacz slajdy „Konfiguracja w jednym miejscu: config.py” i „Dobre praktyki: .env.example w repozytorium”. Rejestr wersji i pułapkę z klamrami oraz brakującymi parametrami znajdziesz w slajdach „Wersjonowanie promptów w kodzie” i „Pułapka: klamry w szablonie i brakujące parametry”. Zwróć uwagę na to, jak `str.format` traktuje literalne klamry i jaki błąd zgłasza przy braku klucza (`KeyError`).

&nbsp;
> :no_entry: *Jeśli nie posiadasz materiałów do tego zadania tj. **PDF, projekt + Code Review**, znajdziesz je na stronie [devmentor.pl](https://devmentor.pl/workshop-python-ai-m1)*

> :arrow_left: [*poprzednie zadanie*](./../01) | [*następne zadanie*](./../03) :arrow_right:
