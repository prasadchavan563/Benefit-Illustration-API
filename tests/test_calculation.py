from app.domain.services.calculation_engine import CalculationEngine

class MockPolicy:
    modal_premium = 20000
    premium_frequency = "Yearly"
    pt = 10
    ppt = 5
    sum_assured = 500000

def test_calculation():
    engine = CalculationEngine()
    result = engine.calculate(MockPolicy())

    assert len(result) == 10
    assert result[0]["premium_paid"] == 20000