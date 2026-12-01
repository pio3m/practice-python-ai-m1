"""Zadanie #02: szablony promptów z wersjonowaniem i konfiguracja z .env."""

import os

from dotenv import load_dotenv  # pip install -r requirements.txt


# TODO: klasa DocumentPromptTemplate (name, version, template) z metodą render(**params)
#       - brakujące parametry -> ValueError z nazwami wszystkich brakujących
#       - nadmiarowe parametry są ignorowane
#       - literalne klamry w treści (JSON w v2) muszą zostać w wyniku


# TODO: rejestr szablonów (invoice_summary v1/v2, contract_review v1)


# TODO: funkcja get_prompt(name, version=None)
#       - version=None -> najnowsza wersja
#       - nieznana nazwa lub wersja -> KeyError z czytelnym komunikatem


# TODO: funkcja load_config()
#       - wczytaj .env, zwróć OPENAI_API_KEY, DEFAULT_MODEL, REQUEST_TIMEOUT (int), PROMPT_VERSION
#       - brak OPENAI_API_KEY -> RuntimeError (bez wartości klucza w komunikacie)


if __name__ == "__main__":
    # TODO: pokaż v1 i v2 invoice_summary dla tych samych parametrów
    # TODO: pokaż contract_review
    # TODO: pokaż obsługę brakujących parametrów
    # TODO: wypisz konfigurację bez pełnego klucza API
    pass
