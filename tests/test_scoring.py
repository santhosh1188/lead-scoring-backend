import pytest
from app.models import Lead, Offer
from app.scoring import score_leads

def test_rule_scoring():
    offer = Offer(name="Test Offer", value_props=["Test"], ideal_use_cases=["saas"])
    lead = Lead(
        name="Test Lead",
        role="Head of Growth",
        company="TestCo",
        industry="SaaS",
        location="USA",
        linkedin_bio="Experienced growth leader"
    )
    
    scored_leads = score_leads([lead], offer)
    assert scored_leads[0].score >= 50 
    assert scored_leads[0].intent in ["High", "Medium", "Low"]

def test_incomplete_data():
    offer = Offer(name="Test Offer", value_props=["Test"], ideal_use_cases=["saas"])
    lead = Lead(
        name="Test Lead",
        role="",
        company="TestCo",
        industry="SaaS",
        location="USA",
        linkedin_bio=""
    )
    
    scored_leads = score_leads([lead], offer)
    assert scored_leads[0].score < 60 