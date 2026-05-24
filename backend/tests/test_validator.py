import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from models.models import TripConstraints
from engines.input_validator import InputValidator

def test_valid_input():
    c = TripConstraints(
        country="India", budget=20000, numDays=7,
        numCities=3, interests=["beach"],
        planningMode="pure"
    )
    v = InputValidator(c)
    v.validate()
    print("test_valid_input warnings:", v.warnings)

def test_too_few_days():
    c = TripConstraints(
        country="India", budget=20000, numDays=3,
        numCities=5, interests=["beach"],
        planningMode="pure"
    )
    v = InputValidator(c)
    v.validate()
    assert not v.is_valid(), "Should be invalid — too few days"
    print("test_too_few_days PASSED:", v.warnings)

def test_low_budget():
    c = TripConstraints(
        country="India", budget=500, numDays=7,
        numCities=3, interests=["beach"],
        planningMode="pure"
    )
    v = InputValidator(c)
    v.validate()
    assert not v.is_valid(), "Should be invalid — budget too low"
    print("test_low_budget PASSED:", v.warnings)

if __name__ == "__main__":
    test_valid_input()
    test_too_few_days()
    test_low_budget()
    print("All InputValidator tests passed.")
