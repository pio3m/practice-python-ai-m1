import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from starter import (  # noqa: E402
    AuthError,
    DocumentAssistant,
    build_side_effect,
    load_scenarios,
    run_scenario,
)

SCENARIOS = load_scenarios()


@pytest.mark.parametrize("scenario", SCENARIOS, ids=[s["id"] for s in SCENARIOS])
def test_scenario_outcome(scenario):
    # TODO: uruchom scenariusz (run_scenario albo własna atrapa)
    # TODO: sprawdź, że liczba wywołań klienta <= 3
    # TODO: przy sukcesie sprawdź, że answer == tekst ostatniego użytego wyniku 'ok'
    # TODO: jeśli pierwszy wynik to 'auth_error', sprawdź, że było dokładnie 1 wywołanie
    pass


@pytest.mark.eval
def test_eval_answer_quality():
    # Test ewaluacyjny: wymaga prawdziwego API, więc nie jest częścią testów jednostkowych.
    pytest.skip("Wymaga prawdziwego klucza API - uruchamiany osobno.")
