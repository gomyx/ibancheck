import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'src'))
from ibancheck.core import validate, check_digits
assert validate("GB82 WEST 1234 5698 7654 32")["ok"] and validate("DE89370400440532013000")["formatted"] == "DE89 3704 0044 0532 0130 00"
assert not validate("GB82WEST12345698765433")["ok"] and not validate("DE8937040044053201300")["ok"]
assert check_digits("GB", "WEST12345698765432") == "82"
print("ok")
