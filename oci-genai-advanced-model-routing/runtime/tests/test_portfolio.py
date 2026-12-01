from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pytest
from retail.portfolio import MODELS, CASES, task, rule, check
from retail.tools import Tools

DATA=Path(__file__).resolve().parents[2]/"files"/"scenario"

@pytest.mark.parametrize("case",CASES)
@pytest.mark.parametrize("variant",(0,1))
def test_portfolio_rules_use_request_content_and_grade(case,variant):
    import json
    prompt,expected=task(case,variant,Tools(DATA),"sample")
    assert rule(prompt)[0]==case
    assert len(set(MODELS.values()))==4
    answer = {"stock":str(expected),"language":"El envío SH-204 llegará el día 6."}.get(case,json.dumps(expected))
    assert check(case,answer,expected)
    assert not check(case,"Unrelated answer",expected)


@pytest.mark.parametrize("case,expected_rule", [("stock","stock"),("language","plan"),("extract","plan"),("plan","plan")])
def test_alternate_wording_is_not_routed_by_fixture_label(case,expected_rule):
    prompt,_=task(case,2,Tools(DATA),"sample")
    assert rule(prompt)[0]==expected_rule


def test_fact_checks_accept_formatting_and_reject_wrong_values():
    assert check("language","SH-204 llegará el día **6**.",6)
    assert not check("language","SH-204 llegará el día **7**.",6)
    expected={"source":"DC","units":60,"freight_usd":60}
    assert check("plan",'{"source":"DC","units":"60","freight_usd":"60"}',expected)
    assert not check("plan",'{"source":"DC","units":60,"freight_usd":"600"}',expected)
