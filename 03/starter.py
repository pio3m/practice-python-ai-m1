import json
from pathlib import Path

MAX_DOCUMENT_TOKENS = 30
OUTPUT_TOKENS_PER_DOCUMENT = 50
INPUT_PRICE_PER_1K = 2.0   # USD, wartość umowna
OUTPUT_PRICE_PER_1K = 6.0  # USD, wartość umowna


def count_tokens(text: str) -> int:
    """Uproszczony estymator: 1 słowo = 1 token.

    W prawdziwym projekcie zastąpisz go tokenizerem z biblioteki tiktoken.
    """
    return len(text.split())


def load_documents() -> list[dict]:
    path = Path(__file__).parent / "data" / "documents.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


documents = load_documents()

# TODO: Ad 1 - łączna liczba tokenów wszystkich dokumentów przed przycinaniem

# TODO: Ad 2 - lista id dokumentów przekraczających MAX_DOCUMENT_TOKENS

# TODO: Ad 3 - przytnij dokumenty strategią head i policz łączną liczbę tokenów po przycięciu

# TODO: Ad 4 - przewidywany koszt partii (USD, 2 miejsca) dla tekstów po przycięciu strategią head

# TODO: Ad 5 - przytnij DOC-004 strategią head_tail i podaj pierwsze słowo drugiej części
