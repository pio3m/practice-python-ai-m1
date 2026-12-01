import json
from pathlib import Path
from unittest.mock import MagicMock

DATA_PATH = Path(__file__).parent / "data" / "fake_responses.json"

PRICE_INPUT_PER_1K = 0.5   # PLN za 1000 tokenów wejściowych
PRICE_OUTPUT_PER_1K = 1.5  # PLN za 1000 tokenów wyjściowych

SYSTEM_PROMPT = "Jesteś asystentem do analizy dokumentów biznesowych. Odpowiadaj zwięźle."


class RateLimitError(Exception):
    """Limit zapytań (HTTP 429)."""


class ServerError(Exception):
    """Błąd serwera (HTTP 5xx)."""


class AuthError(Exception):
    """Niepoprawny klucz API (HTTP 401) - nie ma sensu ponawiać."""


class DocumentAssistant:
    """Kod do przetestowania - nie modyfikuj."""

    def __init__(self, client, max_retries=2):
        self.client = client
        self.max_retries = max_retries

    def build_messages(self, document, question):
        return [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Dokument:\n{document}\n\nPytanie: {question}"},
        ]

    def calculate_cost(self, usage):
        cost = (
            usage["input_tokens"] / 1000 * PRICE_INPUT_PER_1K
            + usage["output_tokens"] / 1000 * PRICE_OUTPUT_PER_1K
        )
        return round(cost, 6)

    def ask(self, document, question):
        messages = self.build_messages(document, question)
        attempts = 0
        while True:
            attempts += 1
            try:
                response = self.client.chat(messages)
                break
            except (RateLimitError, ServerError):
                if attempts > self.max_retries:
                    raise
        return {
            "answer": response["text"],
            "cost": self.calculate_cost(response["usage"]),
            "attempts": attempts,
        }


def load_scenarios():
    with open(DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def build_side_effect(outcomes):
    """Zamień listę outcomes ze scenariusza na listę dla side_effect atrapy."""
    # TODO: dla 'ok' zwróć słownik odpowiedzi, dla pozostałych typów - instancję wyjątku
    return []


def run_scenario(scenario):
    """Uruchom scenariusz na atrapie klienta.

    Zwróć słownik: {"id": ..., "success": bool, "calls": int, "cost": float}
    """
    # TODO: zbuduj MagicMock klienta z side_effect, uruchom DocumentAssistant(client, max_retries=2).ask(...)
    # TODO: przechwyć wyjątki, odczytaj liczbę wywołań z atrapy
    # TODO: zwróć słownik {"id", "success", "calls", "cost"} zamiast None
    return None


def main():
    scenarios = load_scenarios()
    results = [run_scenario(s) for s in scenarios]
    # TODO: policz i wypisz odpowiedzi Ad 1-4 (sukcesy, suma wywołań, suma kosztów, id porażek)
    print(results)


if __name__ == "__main__":
    main()
