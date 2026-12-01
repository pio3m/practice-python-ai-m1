import time
import random  # noqa: F401  (przyda się do jitteru)

from fake_client import (
    APITimeoutError,
    BadRequestError,
    FakeClient,
    RateLimitError,
    ServerError,
)


def call_api_with_retry(
    client,
    messages,
    timeout=10.0,
    max_retries=3,
    base_delay=1.0,
    sleep=time.sleep,
):
    """Wywołuje client.create() z ponawianiem prób."""
    # TODO: przekaż timeout do client.create(messages=..., timeout=...)
    # TODO: ponawiaj dla RateLimitError, ServerError i APITimeoutError
    # TODO: przed ponowieniem wywołaj sleep(base_delay * 2 ** n + jitter)
    # TODO: po wyczerpaniu prób rzuć ostatni wyjątek
    # TODO: BadRequestError (i inne błędy) rzucaj od razu, bez ponawiania
    raise NotImplementedError


MESSAGES = [
    {"role": "system", "content": "Jesteś asystentem analizującym faktury."},
    {"role": "user", "content": "Podaj kwotę brutto faktury FV/2024/001."},
]


def run_scenario(name, expected, outcomes, **kwargs):
    client = FakeClient(outcomes)
    delays = []
    print(f"--- {name}")
    print(f"Oczekiwanie: {expected}")
    try:
        result = call_api_with_retry(
            client, MESSAGES, sleep=delays.append, **kwargs
        )
        outcome = f"odpowiedź: {result['content']!r}"
    except Exception as exc:  # noqa: BLE001
        outcome = f"wyjątek: {type(exc).__name__}"
    print(f"Wynik: prób={len(client.calls)}, oczekiwania={[round(d, 2) for d in delays]}, {outcome}")
    timeouts = {call["timeout"] for call in client.calls}
    print(f"Przekazane timeouty: {timeouts}")


if __name__ == "__main__":
    # Scenariusz 1: 1 próba, brak oczekiwania, zwrócona odpowiedź.
    run_scenario("Sukces od razu", "1 próba, brak oczekiwań, odpowiedź", [])

    # Scenariusz 2: 3 próby, 2 oczekiwania: ok. 1.0-2.0 s oraz 2.0-3.0 s.
    run_scenario(
        "Dwa razy 429, potem sukces",
        "3 próby, 2 oczekiwania (1-2 s i 2-3 s), odpowiedź",
        [RateLimitError(), RateLimitError()],
    )

    # Scenariusz 3: 3 próby, 2 oczekiwania (1-2 s i 2-3 s), na końcu ServerError.
    run_scenario(
        "Ciągłe 503 przy max_retries=2",
        "3 próby, 2 oczekiwania (1-2 s i 2-3 s), wyjątek: ServerError",
        [ServerError(), ServerError(), ServerError(), ServerError()],
        max_retries=2,
        timeout=5.0,
    )

    # Scenariusz 4: 1 próba, brak oczekiwań, wyjątek BadRequestError.
    run_scenario(
        "Błąd 400",
        "1 próba, brak oczekiwań, wyjątek: BadRequestError",
        [BadRequestError()],
    )

    # Scenariusz 5: 2 próby, 1 oczekiwanie (0.5-1.5 s), odpowiedź.
    run_scenario(
        "Timeout, potem sukces (base_delay=0.5)",
        "2 próby, 1 oczekiwanie (0.5-1.5 s), odpowiedź",
        [APITimeoutError()],
        base_delay=0.5,
    )
