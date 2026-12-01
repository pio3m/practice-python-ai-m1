"""Atrapa klienta LLM API do ćwiczeń. Nie modyfikuj tego pliku."""


class APIError(Exception):
    """Bazowy błąd HTTP zwracany przez API."""

    status_code = 0

    def __init__(self, message=""):
        super().__init__(message or f"HTTP {self.status_code}")


class RateLimitError(APIError):
    status_code = 429


class ServerError(APIError):
    status_code = 503


class BadRequestError(APIError):
    status_code = 400


class APITimeoutError(Exception):
    """Przekroczono czas oczekiwania na odpowiedź."""


DEFAULT_RESPONSE = {
    "content": "Faktura FV/2024/001: kwota brutto 1230.00 PLN.",
    "usage": {"input_tokens": 120, "output_tokens": 25},
}


class FakeClient:
    """Klient zwracający kolejno wyniki z listy `outcomes`.

    Element listy może być wyjątkiem (zostanie rzucony) albo słownikiem
    odpowiedzi (zostanie zwrócony). Po wyczerpaniu listy zwracana jest
    domyślna poprawna odpowiedź.
    """

    def __init__(self, outcomes=None):
        self._outcomes = list(outcomes or [])
        self.calls = []

    def create(self, messages, timeout):
        self.calls.append({"messages": messages, "timeout": timeout})
        if self._outcomes:
            outcome = self._outcomes.pop(0)
            if isinstance(outcome, BaseException):
                raise outcome
            return outcome
        return dict(DEFAULT_RESPONSE)
