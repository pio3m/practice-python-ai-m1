> :white_check_mark: *Jeśli będziesz mieć problem z rozwiązaniem tego zadania, napisz bezpośrednio do swojego mentora na Slacku (dotyczy [mentee](https://devmentor.pl/mentoring/)) lub poproś o pomoc na ogólnodostępnej i bezpłatnej [społeczności na Discordzie](https://devmentor.pl/discord). Pamiętaj, aby treść Twojego wpisu spełniała [odpowiednie kryteria](https://devmentor.pl/jak-prosic-o-pomoc/).*

&nbsp;

# `#01` Skomponuj wiadomości dla faktury (System Prompt + User Message)

Pracujesz nad modułem „Invoice summarizer” w Enterprise Document Assistant. Zanim wyślesz zapytanie do LLM API, musisz przygotować listę wiadomości, w której instrukcje dla modelu są oddzielone od danych faktury i pytania użytkownika.

W pliku `starter.py` masz gotowy słownik z danymi faktury oraz stałą z pytaniem użytkownika. Dane są już wczytane, a Ty uzupełniasz funkcję `build_messages()`.

Struktura danych faktury (`INVOICE`):
- `id` – identyfikator dokumentu (`str`),
- `vendor` – nazwa sprzedawcy (`str`),
- `issue_date` – data wystawienia w formacie `YYYY-MM-DD` (`str`),
- `currency` – waluta faktury (`str`),
- `total_gross` – kwota brutto (`float`),
- `items` – lista pozycji, każda z polami `name` (`str`) i `net_price` (`float`).

Twoim zadaniem jest:

- Uzupełnić funkcję `build_messages(invoice, question)` tak, aby zwracała listę dokładnie dwóch słowników w formacie `{"role": ..., "content": ...}`.
- Pierwsza wiadomość ma mieć rolę `system`. Jej treść ma zawierać: personę (rolę asystenta, np. analityk finansowy), instrukcje operacyjne (np. podsumuj fakturę), twarde ograniczenia (np. nie zgaduj brakujących danych) oraz oczekiwaną formę odpowiedzi (np. max 3 punkty po polsku).
- Druga wiadomość ma mieć rolę `user`. Jej treść ma zawierać zmienny kontekst, czyli identyfikator faktury, sprzedawcę, datę wystawienia, walutę, kwotę brutto i nazwy wszystkich pozycji, a po nim pytanie użytkownika przekazane w argumencie `question`.
- Nie umieszczaj danych konkretnej faktury w wiadomości `system`. Funkcja ma działać dla dowolnej faktury o takiej samej strukturze.
- W bloku `if __name__ == "__main__":` wywołać funkcję dla `INVOICE` i `QUESTION` oraz wypisać wynik w czytelnej formie (np. `json.dumps(..., indent=2, ensure_ascii=False)`).
- Sprawdzić, czy zmiana `QUESTION` zmienia tylko wiadomość `user`, a `system` pozostaje taka sama.

**Podpowiedź:**  
Wróć do slajdów „Anatomia zapytania do LLM API”, „System Prompt: cztery elementy skutecznej instrukcji”, „User Message: zmienny kontekst i zapytanie” oraz „Kod: funkcja build_messages() dla faktury”. Do złożenia tekstu z pozycji faktury przydadzą się f-stringi i metoda `str.join()`.

&nbsp;
> :no_entry: *Jeśli nie posiadasz materiałów do tego zadania tj. **PDF, projekt + Code Review**, znajdziesz je na stronie [devmentor.pl](https://devmentor.pl/workshop-python-ai-m1)*

> :arrow_left: ~~*poprzednie zadanie*~~ | [*następne zadanie*](./../02) :arrow_right:
