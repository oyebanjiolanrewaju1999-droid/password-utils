from password_utils import strength

def test_short is weak():
  assert strength("abc") == "weak"

def test_mixed_is_strong():
  assert strength("Abcdef1!") == "strong"
