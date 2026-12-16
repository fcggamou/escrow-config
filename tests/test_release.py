def test_destination():
    from escrow.release import destination
    assert destination().startswith("0x")
