from pipeline_logic import validate

def test_valid():
    assert validate([{"order_id": "1", "price": "10"}]) == []

def test_invalid():
    assert len(validate([{"order_id": "1", "price": "-1"}, {"order_id": "1", "price": "bad"}])) == 3

def test_empty():
    assert validate([]) == ["empty dataset"]

def test_missing_and_nan():
    assert len(validate([{"order_id": "", "price": "NaN"}])) == 2
