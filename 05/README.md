> :white_check_mark: *Jeśli będziesz mieć problem z rozwiązaniem tego zadania, napisz bezpośrednio do swojego mentora na Slacku (dotyczy [mentee](https://devmentor.pl/mentoring/)) lub poproś o pomoc na ogólnodostępnej i bezpłatnej [społeczności na Discordzie](https://devmentor.pl/discord). Pamiętaj, aby treść Twojego wpisu spełniała [odpowiednie kryteria](https://devmentor.pl/jak-prosic-o-pomoc/).*

&nbsp;

# `#05` Napisz testy jednostkowe z atrapami (Mock/Stub) dla klienta LLM

Zespół rozwija `DocumentAssistant`, czyli backend, który wysyła dokumenty do modelu językowego. Nikt nie chce płacić za prawdziwe API przy każdym uruchomieniu CI. Dlatego odizolujesz kod od sieci atrapami i oddzielisz testy jednostkowe od testów ewaluacyjnych.

W pliku `starter.py` dostajesz gotową klasę `DocumentAssistant` (kod do przetestowania, nie modyfikuj go):

- `DocumentAssistant(client, max_retries=2)` – `client` to obiekt z metodą `chat(messages)`,
- `ask(document, question)` – wywołuje `client.chat(...)`. Przy `RateLimitError` lub `ServerError` ponawia próbę, maksymalnie `max_retries` razy (czyli łącznie najwyżej 3 wywołania). Przy `AuthError` nie ponawia i od razu zgłasza wyjątek. Po sukcesie zwraca słownik z kluczami `answer`, `cost` i `attempts`; po wyczerpaniu prób zgłasza ostatni wyjątek.

Scenariusze awarii są zapisane w `data/fake_responses.json`. To lista obiektów:

- `id` – identyfikator scenariusza (`TEXT`),
- `document` – treść dokumentu (`TEXT`),
- `question` – pytanie użytkownika (`TEXT`),
- `outcomes` – kolejne wyniki kolejnych wywołań klienta (lista obiektów z polem `type`):
  - `ok` – udana odpowiedź: pola `text` (`TEXT`) oraz `usage` z `input_tokens` i `output_tokens` (`INT`),
  - `rate_limit` – klient zgłasza `RateLimitError`,
  - `server_error` – klient zgłasza `ServerError`,
  - `auth_error` – klient zgłasza `AuthError`.

Odpowiedź udanego wywołania ma postać `{"text": ..., "usage": {"input_tokens": ..., "output_tokens": ...}}`. Jeśli scenariusz ma więcej wyników niż wykonano wywołań, nadmiarowe wyniki są po prostu nieużyte.

Twoje zadania:

1. W `starter.py` uzupełnij `build_side_effect(outcomes)` i `run_scenario(scenario)`. Funkcja `run_scenario` ma zbudować atrapę klienta (bez sieci) zasilaną kolejnymi wynikami scenariusza i uruchomić `DocumentAssistant(client, max_retries=2).ask(...)`. Ma zwrócić słownik `{"id", "success", "calls", "cost"}`:
   - `success` – `True`, gdy `ask` zwróciło odpowiedź. Wyjątek z `ask` ma być przechwycony, a nie przerwać program,
   - `calls` – liczba faktycznych wywołań `client.chat`,
   - `cost` – koszt z odpowiedzi albo `0.0` przy porażce.

   Następnie uruchom wszystkie scenariusze i podaj, **ile z nich zakończyło się sukcesem**.
2. Podaj **łączną liczbę wywołań** `client.chat` we wszystkich scenariuszach.
3. Podaj **łączny koszt** (PLN) odpowiedzi zakończonych sukcesem, zaokrąglony do 2 miejsc po przecinku.
4. Podaj **listę `id` scenariuszy zakończonych wyjątkiem** w kolejności z pliku.
5. W `tests/test_assistant.py` uzupełnij test parametryzowany (jeden przypadek na scenariusz). Test ma sprawdzać, że:
   - liczba wywołań klienta nie przekracza 3,
   - przy sukcesie `answer` jest równy tekstowi z ostatniego użytego wyniku `ok`,
   - przy `auth_error` było dokładnie jedno wywołanie.

   Test `@pytest.mark.eval` zostaw bez zmian (to szkielet testu ewaluacyjnego, który wymagałby prawdziwego API). Utwórz `pytest.ini` tak, aby marker `eval` był zarejestrowany, a domyślne `pytest` **nie uruchamiało** testów z tym markerem. Uruchom `pytest -q` w katalogu zadania i podaj, ile testów przeszło i ile zostało odfiltrowanych (`deselected`).

**Podpowiedź:**  
Zajrzyj do dokumentacji modułu `unittest.mock`: `MagicMock`, atrybuty `call_count` i `call_args` oraz parametr `side_effect`. Przyjmuje on listę, a elementy będące wyjątkami są zgłaszane, nie zwracane. Dla pytest sprawdź `@pytest.mark.parametrize`, plik `pytest.ini` (opcje `markers` i `addopts`) oraz wybór testów przez `-m`.

&nbsp;

**Prawidłowe odpowiedzi:**

- **Ad 1:** `5`
- **Ad 2:** `16`
- **Ad 3:** `6.30`
- **Ad 4:** `ctr-002`, `rep-001`, `ctr-003`
- **Ad 5:** `8 passed, 1 deselected`

&nbsp;
> :no_entry: *Jeśli nie posiadasz materiałów do tego zadania tj. **PDF, projekt + Code Review**, znajdziesz je na stronie [devmentor.pl](https://devmentor.pl/workshop-python-ai-m1)*

> :arrow_left: [*poprzednie zadanie*](./../04) | ~~*następne zadanie*~~ :arrow_right:
