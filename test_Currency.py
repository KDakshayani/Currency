from Currency import inr_to_usd

def test_conversion():
    assert inr_to_usd(980) == 10

def test_conversion2():
    assert inr_to_usd(1960) == 20