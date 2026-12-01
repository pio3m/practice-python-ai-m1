import json

INVOICE = {
    "id": "INV-2024-0042",
    "vendor": "Nordic Office Supplies Sp. z o.o.",
    "issue_date": "2024-03-15",
    "currency": "PLN",
    "total_gross": 1845.00,
    "items": [
        {"name": "Papier A4 (karton 5 ryz)", "net_price": 450.00},
        {"name": "Toner do drukarki HP", "net_price": 720.00},
        {"name": "Segregatory (zestaw 20 szt.)", "net_price": 330.00},
    ],
}

QUESTION = "Podsumuj tę fakturę i wskaż, która pozycja jest najdroższa."


def build_messages(invoice: dict, question: str) -> list[dict]:
    # TODO: zbuduj wiadomość z rolą "system" (persona, instrukcje, ograniczenia, format odpowiedzi)
    # TODO: zbuduj wiadomość z rolą "user" (dane faktury + pytanie użytkownika)
    # TODO: zwróć listę dwóch wiadomości
    pass


if __name__ == "__main__":
    # TODO: wywołaj build_messages(INVOICE, QUESTION) i wypisz wynik
    pass
