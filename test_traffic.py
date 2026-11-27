from traffic import traffic_fine

def test_no_helmet():
    assert traffic_fine("No Helmet") == 500

def test_signal_jumping():
    assert traffic_fine("Signal Jumping") == 1000

def test_over_speeding():
    assert traffic_fine("Over Speeding") == 2000