> :white_check_mark: *Jeśli będziesz mieć problem z rozwiązaniem tego zadania, napisz bezpośrednio do swojego mentora na Slacku (dotyczy [mentee](https://devmentor.pl/mentoring/)) lub poproś o pomoc na ogólnodostępnej i bezpłatnej [społeczności na Discordzie](https://devmentor.pl/discord). Pamiętaj, aby treść Twojego wpisu spełniała [odpowiednie kryteria](https://devmentor.pl/jak-prosic-o-pomoc/).*

&nbsp;

# `#04` Dodaj retry, timeout i obsługę błędów w wywołaniu API

Document Assistant wysyła zapytania do zewnętrznego API modelu językowego. Sieć bywa zawodna, a dostawca potrafi odpowiedzieć błędem `429` (rate limit) lub `5xx`. W tym zadaniu zaimplementujesz funkcję `call_api_with_retry()`, która ponawia próby z wykładniczym backoffem i jitterem. Nie potrzebujesz prawdziwego klucza API, bo pracujesz na atrapie `FakeClient` z pliku `fake_client.py`.

Pliki startowe:

- `fake_client.py` – atrapa klienta. Jej **nie modyfikujesz**.
- `starter.py` – szkielet funkcji oraz skrypt z pięcioma scenariuszami do uruchomienia.

Atrapa udostępnia (`fake_client.py`):

- `FakeClient(outcomes)` – `outcomes` to lista wyników zwracanych kolejno przy kolejnych wywołaniach. Element może być wyjątkiem (zostanie rzucony) albo słownikiem odpowiedzi (zostanie zwrócony). Gdy lista się skończy, klient zwraca domyślną poprawną odpowiedź,
- `client.create(messages, timeout)` – symulowane wywołanie API; zwraca słownik z polami `content` (`STR`) i `usage` (`DICT`),
- `client.calls` – lista zapisanych wywołań (`LIST`), każde ma pola `messages` i `timeout`,
- wyjątki: `RateLimitError` (429), `ServerError` (5xx), `APITimeoutError` (przekroczony czas oczekiwania), `BadRequestError` (400). Wyjątki HTTP dziedziczą po `APIError` i mają pole `status_code` (`INT`).

Sygnatura funkcji w `starter.py`:

- `client` – obiekt z metodą `create(messages, timeout)`,
- `messages` – lista wiadomości (`LIST`),
- `timeout` – limit czasu jednego wywołania w sekundach (`FLOAT`), domyślnie `10.0`,
- `max_retries` – liczba **ponowień** po pierwszej nieudanej próbie (`INT`), domyślnie `3`,
- `base_delay` – bazowy czas oczekiwania w sekundach (`FLOAT`), domyślnie `1.0`,
- `sleep` – funkcja usypiająca (`CALLABLE`), domyślnie `time.sleep`. Dzięki niej scenariusze nie czekają naprawdę.

Twoim zadaniem jest:

- zaimplementować `call_api_with_retry()` tak, aby przekazywała `timeout` do `client.create()` przy każdej próbie,
- zwracać odpowiedź klienta przy pierwszej udanej próbie, bez żadnego oczekiwania,
- ponawiać próbę dla `RateLimitError`, `ServerError` i `APITimeoutError`, ale łącznie wykonać maksymalnie `1 + max_retries` prób,
- przed każdym ponowieniem wywołać `sleep()` z czasem `base_delay * 2 ** n + jitter`, gdzie `n` to numer ponowienia liczony od `0`, a `jitter` to losowa liczba z przedziału od `0` do `1` sekundy. Po ostatniej nieudanej próbie **nie** czekasz,
- po wyczerpaniu prób ponownie rzucić ostatni złapany wyjątek (nie zamieniać go na inny i nie zwracać `None`),
- dla `BadRequestError` (i każdego innego błędu spoza listy powyżej) nie ponawiać próby, tylko od razu rzucić wyjątek,
- uruchomić `python starter.py` i sprawdzić, że wynik każdego scenariusza zgadza się z oczekiwaniem opisanym w komentarzu nad nim. Skrypt wypisuje liczbę prób, listę czasów oczekiwania i wynik (odpowiedź lub nazwę wyjątku).

**Podpowiedź:**  
Do pętli ponowień nadaje się `for attempt in range(...)` z blokiem `try` / `except` łapiącym tylko wybrane klasy wyjątków. Losowość znajdziesz w module `random` (`random.uniform`). Przypomnij sobie slajdy „Mechanizm: backoff wykładniczy i jitter” oraz „Własna funkcja call_api_with_retry()” w sekcji 1.3. Wyjątek można zachować w zmiennej i rzucić go po pętli albo użyć samego `raise` w ostatniej iteracji.

&nbsp;
> :no_entry: *Jeśli nie posiadasz materiałów do tego zadania tj. **PDF, projekt + Code Review**, znajdziesz je na stronie [devmentor.pl](https://devmentor.pl/workshop-python-ai-m1)*

> :arrow_left: [*poprzednie zadanie*](./../03) | [*następne zadanie*](./../05) :arrow_right:
