import pytest
from test_case_generator import validate_result, normalize_result

def payload():
    return {"feature_summary":"Login","important_conditions":["email/password"],
    "scenario_categories":["Positive"],"assumptions":[],"test_cases":[{
    "test_case_id":"TC-01","scenario":"Positive","title":"Valid login",
    "preconditions":"Existing user","steps":["Open login","Submit valid details"],
    "test_data":"valid credentials","expected_result":"User signs in","priority":"High"}]}

def test_valid(): validate_result(payload())
def test_duplicate():
    d=payload(); d["test_cases"].append(dict(d["test_cases"][0]))
    with pytest.raises(ValueError, match="Duplicate"): validate_result(d)
def test_priority():
    d=payload(); d["test_cases"][0]["priority"]="Urgent"
    with pytest.raises(ValueError, match="priority"): validate_result(d)
def test_empty_steps():
    d=payload(); d["test_cases"][0]["steps"]=[]
    with pytest.raises(ValueError, match="at least one step"): validate_result(d)
def test_normalize_id():
    d={"test_cases":[{"scenario":"Positive","title":"A","steps":["go"],"preconditions":"None","test_data":"x","expected_result":"y","priority":"Low"}]}
    assert normalize_result(d)["test_cases"][0]["test_case_id"] == "TC-01"
